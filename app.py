# app.py
"""
Main Streamlit application for the Mental Wellness Tracker.
Assembles the user interface, injects custom styles, collects API keys securely,
provides the interactive journal editor, displays the mindfulness breathing bubble,
and renders the dynamic stress insights dashboard.
"""

import streamlit as st
import streamlit.components.v1 as components
import json

# Import custom configurations and service modules
import config
import gemini_service

# 1. Page Configuration
st.set_page_config(
    page_title="MindfulTrack - Exam Stress Tracker",
    page_icon="🧘",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject Premium Custom CSS
st.markdown(config.CUSTOM_CSS, unsafe_allow_html=True)

# 3. Sidebar - API Configuration & Accessibility
st.sidebar.markdown("<h2 style='color:#4fd1c5;font-weight:600;'>⚙️ Settings</h2>", unsafe_allow_html=True)

# Secure API Key configuration
# Checks if key is set in environment variables (backend). If not, falls back to sidebar input.
import os
env_key = os.environ.get("GEMINI_API_KEY", "")

if env_key:
    api_key = env_key
    st.sidebar.markdown(
        "<span style='color:#48bb78; font-weight:600;'>✓ System API Key Active</span>", 
        unsafe_allow_html=True
    )
else:
    api_key = st.sidebar.text_input(
        "Enter Gemini API Key",
        type="password",
        value=st.session_state.get("gemini_api_key", ""),
        help="Your API Key is processed directly through the official google-genai client and never stored on any server."
    )
    if api_key:
        if gemini_service.validate_api_key(api_key):
            st.session_state["gemini_api_key"] = api_key
            st.sidebar.markdown(
                "<span style='color:#48bb78; font-weight:600;'>✓ API Key configured</span>", 
                unsafe_allow_html=True
            )
        else:
            st.sidebar.markdown(
                "<span style='color:#f56565; font-weight:600;'>✗ Invalid API Key format</span>", 
                unsafe_allow_html=True
            )
    else:
        st.sidebar.markdown(
            "<span style='color:#ecc94b; font-weight:600;'>⚠ API Key required for AI analysis</span>", 
            unsafe_allow_html=True
        )

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
    <div style='color:#a0aec0; font-size:0.9rem;'>
        <h4 style='color:#e2e8f0; margin-bottom: 5px;'>About MindfulTrack</h4>
        <p>A specialized companion designed to support student mental wellness during high-stakes competitive exams.</p>
        <p>Built with Streamlit & Gemini-2.5-Flash.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# 4. Main Title Header Card
st.markdown(
    """
    <div class="header-card">
        <h1 class="header-title">🧘 MindfulTrack</h1>
        <p class="header-subtitle">Empathetic Mental Wellness Companion for Competitive Exam Aspirants</p>
    </div>
    """,
    unsafe_allow_html=True
)

# 5. Core Interface Layout (Split into Input Column & Mindfulness Column)
col_left, col_right = st.columns([3, 2], gap="large")

with col_left:
    st.markdown("<h3 style='color:#e2e8f0; font-weight:600; margin-bottom:1rem;'>✏️ Daily Journaling</h3>", unsafe_allow_html=True)
    
    # Interactive Exam Selector
    exam = st.selectbox(
        "Which exam are you preparing for?",
        options=["JEE", "NEET", "UPSC", "GATE", "CAT"],
        index=0
    )
    
    # Render Dynamic Contextual Quote for selected exam
    exam_quote = config.EXAM_QUOTES.get(exam, {"motivation": "", "quick_tip": ""})
    st.markdown(
        f"""
        <div class="dashboard-card">
            <h4 style="margin-top:0px;color:#4fd1c5;font-weight:600;font-size:1.1rem;">💡 Daily {exam} Perspective</h4>
            <p style="font-style: italic; color: #cbd5e0; margin-bottom: 8px;">"{exam_quote['motivation']}"</p>
            <p style="font-size: 0.9rem; color: #a0aec0; margin-top: 0px;"><strong>Tip:</strong> {exam_quote['quick_tip']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Open-ended Journal Area
    journal_text = st.text_area(
        "Write down your thoughts, fears, or how your preparation is going today:",
        placeholder="Today I feel overwhelmed by the mock test scores... I'm worried about my math backlogs...",
        height=200
    )
    
    # Submit & Process
    analyze_button = st.button("Analyze Emotional Patterns 🔍", use_container_width=True)

with col_right:
    st.markdown(
        """
        <h3 style='color:#e2e8f0; font-weight:600; margin-bottom:1rem;'>
            <span class="pulse-dot"></span>Mindful Breathing Drill
        </h3>
        """, 
        unsafe_allow_html=True
    )
    
    st.markdown(
        """
        <div class="dashboard-card" style="padding-bottom: 5px;">
            <p style="color:#cbd5e0; margin-top:0; font-size:0.95rem;">
                Match your breath to the expanding bubble below to calm your autonomic nervous system.
            </p>
            <ul style="color:#cbd5e0; font-size:0.85rem; padding-left:1.2rem; margin-bottom:10px;">
                <li><strong>Inhale</strong> through your nose as the bubble expands (4s)</li>
                <li><strong>Hold</strong> your breath as the bubble remains full (7s)</li>
                <li><strong>Exhale</strong> through your mouth as the bubble contracts (8s)</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Render Breathing Bubble HTML inside an Iframe
    components.html(config.BREATHING_HTML, height=310, scrolling=False)


# 6. Action Processing & Pattern Insights Dashboard
if analyze_button:
    if not api_key:
        st.error("Please enter a valid Gemini API Key in the settings sidebar to perform the analysis.")
    elif not journal_text.strip():
        st.warning("Please write something in your journal before running the analysis.")
    else:
        with st.spinner("Analyzing emotional patterns & stress markers..."):
            try:
                # Call AI service layer
                analysis = gemini_service.analyze_journal_entry(api_key, exam, journal_text)
                
                # Store in session state to persist
                st.session_state["analysis_results"] = analysis
                st.toast("Emotional pattern analysis complete!", icon="🧠")
            except Exception as e:
                st.error(f"Analysis failed: {str(e)}")

# Render dashboard if results exist in session state
if "analysis_results" in st.session_state:
    analysis = st.session_state["analysis_results"]
    
    st.markdown("---")
    st.markdown("<h2 style='color:#e2e8f0; font-weight:800; margin-bottom:1.5rem;'>🧠 Pattern Insights Dashboard</h2>", unsafe_allow_html=True)
    
    # Format stress level css class
    stress_val = analysis.stress_level.lower()
    badge_class = "stress-low"
    if "moderate" in stress_val:
        badge_class = "stress-moderate"
    elif "high" in stress_val:
        badge_class = "stress-high"
    elif "severe" in stress_val:
        badge_class = "stress-severe"
        
    st.markdown(
        f"""
        <div class="dashboard-card" style="border-left: 4px solid #4fd1c5;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
                <div>
                    <h3 style="margin:0 0 5px 0; color:#e2e8f0; font-weight:600;">Emotional Diagnostics</h3>
                    <p style="color:#a0aec0; margin:0; font-size:0.9rem;">AI breakdown based on exam journaling content</p>
                </div>
                <div>
                    <span class="stress-badge {badge_class}">Stress Level: {analysis.stress_level}</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    col1, col2 = st.columns(2, gap="medium")
    
    with col1:
        st.markdown(
            f"""
            <div class="dashboard-card" style="height: 100%;">
                <h4 style="color:#fc8181; font-weight:600; margin-top:0;">⚠️ Discovered Emotional Triggers</h4>
                <p style="color:#a0aec0; font-size:0.9rem; margin-bottom:1rem;">
                    Key stressors identified in your journal context:
                </p>
                <ul style="color:#e2e8f0; padding-left: 1.2rem; font-size:0.95rem;">
                    {"".join(f"<li style='margin-bottom:8px;'><span class='highlight-trigger'>{trigger}</span></li>" for trigger in analysis.stressors)}
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )
        
    with col2:
        st.markdown(
            f"""
            <div class="dashboard-card" style="height: 100%;">
                <h4 style="color:#63b3ed; font-weight:600; margin-top:0;">🛡️ Tailored Coping Mechanisms</h4>
                <p style="color:#a0aec0; font-size:0.9rem; margin-bottom:1rem;">
                    Actionable strategies for your current state:
                </p>
                <ol style="color:#e2e8f0; padding-left: 1.2rem; font-size:0.95rem;">
                    {"".join(f"<li style='margin-bottom:8px;'><span class='highlight-tip'>{mechanism}</span></li>" for mechanism in analysis.coping_mechanisms)}
                </ol>
            </div>
            """,
            unsafe_allow_html=True
        )
        
    st.markdown(
        f"""
        <div class="dashboard-card" style="background: linear-gradient(135deg, rgba(79, 209, 197, 0.08) 0%, rgba(99, 179, 237, 0.08) 100%);">
            <h4 style="color:#4fd1c5; font-weight:600; margin-top:0;">💌 Mindful Encouragement</h4>
            <p style="color:#f7fafc; font-size:1.05rem; line-height:1.6; margin-bottom:0; font-style:italic;">
                "{analysis.encouragement}"
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown(
        f"""
        <div class="dashboard-card">
            <h4 style="color:#a0aec0; font-weight:600; margin-top:0; font-size:0.95rem;">🧘 Recommended Mindfulness Drill</h4>
            <p style="color:#cbd5e0; font-size:0.95rem; margin-bottom:0; line-height:1.5;">
                {analysis.mindfulness_exercise}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
