# gemini_service.py
"""
AI Service Layer for Mental Wellness Tracker.
Handles configuration of the google-genai SDK, sets up system instructions,
defines Pydantic schemas for structured output analysis, and executes API calls safely.
"""

from typing import List, Optional
from pydantic import BaseModel, Field, ValidationError
from google import genai
from google.genai import types
from google.genai.errors import APIError

# Pydantic model for structured, reliable JSON output from Gemini
class JournalAnalysis(BaseModel):
    stress_level: str = Field(
        description="Estimated stress level. Must be exactly one of: Low, Moderate, High, Severe"
    )
    stressors: List[str] = Field(
        description="List of specific hidden/explicit stressors or emotional triggers discovered in the journal entry"
    )
    coping_mechanisms: List[str] = Field(
        description="3 tailored, highly actionable, and practical coping mechanisms for the student"
    )
    mindfulness_exercise: str = Field(
        description="A short, custom-tailored 4-7-8 breathing or mindfulness exercise matching their stress level"
    )
    encouragement: str = Field(
        description="A warm, empathetic, and motivational note tailored to the student preparing for this specific exam"
    )

def validate_api_key(api_key: str) -> bool:
    """
    Validates if an API key is provided and fits the basic format.
    Does not make an API request (to prevent unnecessary network calls).
    """
    if not api_key:
        return False
    # Basic check for key structure (e.g. non-empty and has reasonable length)
    return len(api_key.strip()) > 10

def analyze_journal_entry(api_key: str, exam: str, journal_text: str) -> JournalAnalysis:
    """
    Analyzes the user's journal entry using gemini-2.5-flash and structured schema.
    
    Args:
        api_key: The user's Google GenAI API key.
        exam: The target exam (e.g. NEET, JEE, UPSC, GATE, CAT).
        journal_text: The open-ended text entry by the student.
        
    Returns:
        JournalAnalysis: Pydantic validated object containing the structured analysis.
        
    Raises:
        ValueError: If inputs are invalid or the API key is missing.
        APIError: If the Gemini API returns a service/authentication error.
        ValidationError: If the output does not conform to the expected Pydantic schema.
        Exception: For unexpected errors.
    """
    if not api_key or not api_key.strip():
        raise ValueError("Gemini API key is required. Please input your key in the sidebar.")
    
    if not journal_text or not journal_text.strip():
        raise ValueError("Journal entry cannot be empty. Tell me how you're feeling.")

    # Initialize the Google GenAI Client
    client = genai.Client(api_key=api_key.strip())
    
    # Empathetic counseling persona for competitive exam aspirants
    system_instruction = (
        f"You are a specialized student counselor for competitive entrance exams in India (NEET, JEE, UPSC, GATE, CAT). "
        f"Your task is to analyze the student's journal entry for the target exam: {exam}. "
        f"1. Evaluate their stress level ('Low', 'Moderate', 'High', or 'Severe'). "
        f"2. Discover hidden or explicit stressors (e.g., mock test anxiety, peer pressure, physical fatigue, backlog guilt). "
        f"3. Offer 3 tailored, highly actionable coping steps. "
        f"4. Detail a short mindfulness or breathing drill suitable for their state. "
        f"5. Write an encouraging, warm closing message specifically referencing the pressures of {exam}. "
        f"You must strictly output JSON matching the requested schema."
    )
    
    prompt = f"Student Journal Entry:\n\"\"\"\n{journal_text.strip()}\n\"\"\""
    
    try:
        # Request content from gemini-2.5-flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                response_schema=JournalAnalysis,
                temperature=0.2, # Low temperature to prevent hallucinating incorrect stress levels
            )
        )
        
        if not response.text:
            raise APIError("Empty response received from the Gemini API.")
            
        # Validate response structure using Pydantic
        analysis = JournalAnalysis.model_validate_json(response.text)
        return analysis

    except APIError as e:
        # Re-raise standard API errors with clear messages
        raise RuntimeError(f"Gemini API Error: {str(e)}")
    except ValidationError as e:
        # Handle schema mismatch gracefully
        raise RuntimeError(f"Failed to parse analysis schema correctly: {str(e)}")
    except Exception as e:
        # Catch-all for unexpected issues
        raise RuntimeError(f"An unexpected error occurred during analysis: {str(e)}")
