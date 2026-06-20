# test_app.py
"""
Unit Test Suite for the Mental Wellness Tracker.
Verifies API key formatting validation, input sanitation,
and structured output parsing using standard unittest.
"""

import unittest
from unittest.mock import MagicMock, patch
import gemini_service

class TestMentalWellnessApp(unittest.TestCase):
    
    def test_validate_api_key_check(self):
        """Verifies that API key syntax validation is functioning."""
        # Too short / empty keys should fail
        self.assertFalse(gemini_service.validate_api_key(""))
        self.assertFalse(gemini_service.validate_api_key("12345"))
        # Valid length key should pass validation
        self.assertTrue(gemini_service.validate_api_key("AQ.Ab8RN6IOTmL0wlNQrvOtqEJKu22G-X35jJ53JNMfhF4zOX5FFQ"))

    def test_analyze_journal_entry_empty_validation(self):
        """Verifies that missing key or empty journal raises correct ValueErrors."""
        # Test missing API Key
        with self.assertRaisesRegex(ValueError, "Gemini API key is required"):
            gemini_service.analyze_journal_entry("", "JEE", "I am worried about my revision.")
            
        # Test empty journal entry
        with self.assertRaisesRegex(ValueError, "Journal entry cannot be empty"):
            gemini_service.analyze_journal_entry("some_dummy_key_123456", "NEET", "")

    @patch("gemini_service.genai.Client")
    def test_analyze_journal_entry_mock_success(self, mock_genai_client):
        """
        Simulates a successful structured JSON response from Gemini
        and checks if the service parses it into the Pydantic schema correctly.
        """
        # Create mock response object
        mock_response = MagicMock()
        # Mock text output matching JournalAnalysis schema structure
        mock_response.text = """
        {
            "stress_level": "Moderate",
            "stressors": ["time management during mocks", "organic chemistry backlogs"],
            "coping_mechanisms": [
                "Break your chemistry study sessions into 25-minute Pomodoros.",
                "Review only mistakes from mocks, not the entire test.",
                "Take a 5-minute walk without your phone after each study block."
            ],
            "mindfulness_exercise": "Practice the 4-7-8 breathing bubble exercise on the right side of the dashboard 3 times.",
            "encouragement": "JEE chemistry is challenging, but your logical approach to backlogs will pay off. Take it one question at a time."
        }
        """
        
        # Setup mock client behavior
        mock_client_instance = MagicMock()
        mock_client_instance.models.generate_content.return_value = mock_response
        mock_genai_client.return_value = mock_client_instance
        
        # Run the service function
        result = gemini_service.analyze_journal_entry(
            api_key="AQ.Ab8RN6IOTmL0wlNQrvOtqEJKu22G-X35jJ53JNMfhF4zOX5FFQ",
            exam="JEE",
            journal_text="I am really stressed about organic chemistry backlogs and managing my time in JEE mocks."
        )
        
        # Assertions to check proper schema parsing
        self.assertEqual(result.stress_level, "Moderate")
        self.assertEqual(len(result.stressors), 2)
        self.assertIn("organic chemistry backlogs", result.stressors)
        self.assertEqual(len(result.coping_mechanisms), 3)
        self.assertIn("Pomodoros", result.coping_mechanisms[0])
        self.assertIn("JEE chemistry", result.encouragement)
        
        # Verify calls
        mock_client_instance.models.generate_content.assert_called_once()

    @patch("gemini_service.genai.Client")
    def test_analyze_journal_entry_api_failure(self, mock_genai_client):
        """Verifies that API exception raising is handled gracefully by raising RuntimeErrors."""
        # Setup mock to raise an error
        mock_client_instance = MagicMock()
        mock_client_instance.models.generate_content.side_effect = Exception("API quota exceeded")
        mock_genai_client.return_value = mock_client_instance
        
        # Verify custom runtime error wrap
        with self.assertRaisesRegex(RuntimeError, "An unexpected error occurred during analysis"):
            gemini_service.analyze_journal_entry(
                api_key="dummy_api_key_valid_length",
                exam="UPSC",
                journal_text="Feeling anxious about answer writing deadlines."
            )

if __name__ == "__main__":
    unittest.main()
