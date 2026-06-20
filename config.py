# config.py
"""
Configuration and Styling for the Mental Wellness Tracker application.
Includes customized premium CSS stylesheets, dark-mode accessibility theme variables,
and HTML templates for interactive components like the 4-7-8 breathing bubble.
"""

# Premium Custom CSS for Streamlit Injection
# Designed with vibrant gradients, custom typography (Outfit), and glassmorphism.
CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    /* Apply globally */
    * {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Main Background and Dark-Mode Fallback */
    .stApp {
        background: linear-gradient(135deg, #0e1117 0%, #161a24 100%);
        color: #e2e8f0;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #0d1017 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* Form fields and Text Area */
    div[data-testid="stTextArea"] textarea {
        background-color: #1a202c !important;
        color: #f7fafc !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        padding: 15px !important;
        font-size: 16px !important;
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
    }
    div[data-testid="stTextArea"] textarea:focus {
        border-color: #4fd1c5 !important;
        box-shadow: 0 0 10px rgba(79, 209, 197, 0.2) !important;
    }
    
    /* Premium Styled Header Card */
    .header-card {
        background: linear-gradient(135deg, rgba(79, 209, 197, 0.15) 0%, rgba(99, 179, 237, 0.15) 100%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 2rem;
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
    }
    
    .header-title {
        background: linear-gradient(90deg, #4fd1c5 0%, #63b3ed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .header-subtitle {
        color: #a0aec0;
        font-weight: 300;
        font-size: 1.1rem;
        margin-top: 0px;
    }
    
    /* Card Component */
    .dashboard-card {
        background: rgba(26, 32, 44, 0.65);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .dashboard-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.25);
        border-color: rgba(79, 209, 197, 0.2);
    }
    
    /* Stress level Badges */
    .stress-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 1rem;
    }
    
    .stress-low {
        background-color: rgba(72, 187, 120, 0.2);
        color: #48bb78;
        border: 1px solid rgba(72, 187, 120, 0.4);
    }
    
    .stress-moderate {
        background-color: rgba(236, 201, 75, 0.2);
        color: #ecc94b;
        border: 1px solid rgba(236, 201, 75, 0.4);
    }
    
    .stress-high {
        background-color: rgba(237, 137, 54, 0.2);
        color: #ed8936;
        border: 1px solid rgba(237, 137, 54, 0.4);
    }
    
    .stress-severe {
        background-color: rgba(245, 101, 101, 0.2);
        color: #f56565;
        border: 1px solid rgba(245, 101, 101, 0.4);
        animation: pulse-border 2s infinite;
    }
    
    @keyframes pulse-border {
        0%, 100% { border-color: rgba(245, 101, 101, 0.4); }
        50% { border-color: rgba(245, 101, 101, 1); }
    }
    
    /* Pulse Dot for Active Drill */
    .pulse-dot {
        height: 10px;
        width: 10px;
        background-color: #4fd1c5;
        border-radius: 50%;
        display: inline-block;
        margin-right: 8px;
        animation: pulse 1.5s infinite;
    }
    
    @keyframes pulse {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(79, 209, 197, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(79, 209, 197, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(79, 209, 197, 0); }
    }
    
    /* Styled Submit Button */
    .stButton>button {
        background: linear-gradient(90deg, #4fd1c5 0%, #319795 100%) !important;
        color: #ffffff !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.5rem 2rem !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 15px rgba(79, 209, 197, 0.4);
    }
    
    /* Text highlights */
    .highlight-trigger {
        color: #fc8181;
        font-weight: 600;
    }
    .highlight-tip {
        color: #63b3ed;
        font-weight: 600;
    }
</style>
"""

# HTML/CSS template for the 4-7-8 Breathing Bubble Mindfulness Drill
BREATHING_HTML = """
<!DOCTYPE html>
<html>
<head>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600&display=swap');
        
        body {
            background-color: transparent;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 300px;
            font-family: 'Outfit', sans-serif;
            overflow: hidden;
        }
        
        .breathing-wrapper {
            position: relative;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }

        .bubble-container {
            width: 250px;
            height: 250px;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
        }
        
        .breathing-bubble {
            width: 100px;
            height: 100px;
            border-radius: 50%;
            display: flex;
            justify-content: center;
            align-items: center;
            color: #ffffff;
            font-weight: 600;
            font-size: 1.1rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            box-sizing: border-box;
            user-select: none;
            transition: all 0.5s ease;
            animation: breathe 19s infinite ease-in-out;
        }
        
        .bubble-outline {
            position: absolute;
            width: 230px;
            height: 230px;
            border: 2px dashed rgba(79, 209, 197, 0.25);
            border-radius: 50%;
            pointer-events: none;
            animation: rotate-dashed 40s linear infinite;
        }
        
        @keyframes rotate-dashed {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        /* 4-7-8 Breathing Timeline: Total 19 seconds */
        /* Inhale: 4s (0% -> 21.05%) */
        /* Hold: 7s (21.05% -> 57.89%) */
        /* Exhale: 8s (57.89% -> 100%) */
        @keyframes breathe {
            0%, 100% {
                width: 90px;
                height: 90px;
                background: radial-gradient(circle, rgba(79,209,197,0.3) 0%, rgba(79,209,197,0.85) 100%);
                box-shadow: 0 0 25px rgba(79, 209, 197, 0.4);
                content: "Inhale";
            }
            21.05% {
                width: 220px;
                height: 220px;
                background: radial-gradient(circle, rgba(99,179,237,0.3) 0%, rgba(99,179,237,0.85) 100%);
                box-shadow: 0 0 45px rgba(99, 179, 237, 0.7);
            }
            57.89% {
                width: 220px;
                height: 220px;
                background: radial-gradient(circle, rgba(99,179,237,0.3) 0%, rgba(99,179,237,0.85) 100%);
                box-shadow: 0 0 45px rgba(99, 179, 237, 0.7);
            }
        }
        
        .bubble-text {
            position: absolute;
            color: #ffffff;
            font-weight: 600;
            font-size: 1rem;
            text-align: center;
            pointer-events: none;
            width: 100%;
            height: 100%;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        /* Sync the opacity of instructions text with keyframe phases */
        .text-inhale {
            animation: fade-inhale 19s infinite ease-in-out;
        }
        .text-hold {
            animation: fade-hold 19s infinite ease-in-out;
        }
        .text-exhale {
            animation: fade-exhale 19s infinite ease-in-out;
        }

        @keyframes fade-inhale {
            0%, 100% { opacity: 1; transform: scale(1); }
            20%, 99% { opacity: 0; transform: scale(0.8); }
        }
        @keyframes fade-hold {
            0%, 20.9% { opacity: 0; transform: scale(0.8); }
            21.05%, 57% { opacity: 1; transform: scale(1.1); }
            57.89%, 100% { opacity: 0; transform: scale(0.8); }
        }
        @keyframes fade-exhale {
            0%, 57.7% { opacity: 0; transform: scale(0.8); }
            57.89%, 99% { opacity: 1; transform: scale(1); }
        }
        
        .timing-bar {
            margin-top: 15px;
            color: #a0aec0;
            font-size: 0.9rem;
            font-weight: 300;
            letter-spacing: 0.05em;
        }
    </style>
</head>
<body>
    <div class="breathing-wrapper">
        <div class="bubble-container">
            <div class="bubble-outline"></div>
            <div class="breathing-bubble"></div>
            <div class="bubble-text text-inhale">Inhale<br><span style="font-size: 0.75rem; font-weight: 300;">(4 Sec)</span></div>
            <div class="bubble-text text-hold">Hold<br><span style="font-size: 0.75rem; font-weight: 300;">(7 Sec)</span></div>
            <div class="bubble-text text-exhale">Exhale<br><span style="font-size: 0.75rem; font-weight: 300;">(8 Sec)</span></div>
        </div>
        <div class="timing-bar">Inhale 4s ➔ Hold 7s ➔ Exhale 8s</div>
    </div>
</body>
</html>
"""

# Contextual Exam Stress Quotes and Tips
EXAM_QUOTES = {
    "JEE": {
        "motivation": "A single test sheet doesn't define your capacity. Keep solving, step by step.",
        "quick_tip": "If a physics or math problem blocks you, stand up, take 3 deep breaths, and restart with a clean sketch."
    },
    "NEET": {
        "motivation": "Your dream of healing others starts with caring for your own mind today.",
        "quick_tip": "Active recall and flashcards are effective, but sleep is when consolidation happens. Prioritize 7+ hours."
    },
    "UPSC": {
        "motivation": "This journey is building your character, resilience, and vision. Trust the process.",
        "quick_tip": "Break the vast syllabus into micro-topics. Focus entirely on today's micro-goal rather than the mountain ahead."
    },
    "GATE": {
        "motivation": "Concept clarity is power. Small daily increments lead to massive long-term compound results.",
        "quick_tip": "Practice virtual calculator math without stress. Speed increases when the mind is calm."
    },
    "CAT": {
        "motivation": "Solving under time constraints is a mental game. Composure is your best asset.",
        "quick_tip": "In mock tests, if a section goes poorly, wipe the slate clean in your mind before clicking the next section."
    }
}
