
import streamlit as st
import os
from datetime import datetime
from dotenv import load_dotenv
from google import genai

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LearnMate AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. GEMINI API CONFIGURATION
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

# ==========================================
# 3. SESSION STATE
# ==========================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ==========================================
# 4. COMPLETE CSS DESIGN
# ==========================================

st.markdown("""
<style>

/* ==========================================
   MAIN ANIMATED BACKGROUND
========================================== */

.stApp {
    min-height: 100vh !important;

    background:
        radial-gradient(
            ellipse at 15% 20%,
            rgba(124, 58, 237, 0.35),
            transparent 45%
        ),
        radial-gradient(
            ellipse at 85% 80%,
            rgba(6, 182, 212, 0.28),
            transparent 45%
        ),
        linear-gradient(
            120deg,
            #080B1F,
            #17113B,
            #082B3D,
            #101D3D,
            #080B1F
        ) !important;

    background-size:
        200% 200%,
        200% 200%,
        400% 400% !important;

    animation: auroraMove 16s ease-in-out infinite !important;

    color: #F8FAFC !important;
}

/* ==========================================
   AURORA ANIMATION
========================================== */

@keyframes auroraMove {

    0% {
        background-position:
            0% 0%,
            100% 100%,
            0% 50%;
    }

    25% {
        background-position:
            70% 20%,
            30% 80%,
            50% 50%;
    }

    50% {
        background-position:
            100% 100%,
            0% 0%,
            100% 50%;
    }

    75% {
        background-position:
            30% 80%,
            70% 20%,
            50% 50%;
    }

    100% {
        background-position:
            0% 0%,
            100% 100%,
            0% 50%;
    }
}

/* ==========================================
   FLOATING GLOW EFFECTS
========================================== */

.stApp::before {
    content: "";

    position: fixed;

    width: 400px;
    height: 400px;

    top: 15%;
    left: 5%;

    border-radius: 50%;

    background: rgba(139, 92, 246, 0.15);

    filter: blur(100px);

    pointer-events: none;

    z-index: 0;

    animation: floatingGlow 12s ease-in-out infinite alternate;
}

.stApp::after {
    content: "";

    position: fixed;

    width: 450px;
    height: 450px;

    bottom: 5%;
    right: 5%;

    border-radius: 50%;

    background: rgba(6, 182, 212, 0.15);

    filter: blur(110px);

    pointer-events: none;

    z-index: 0;

    animation: floatingGlow 15s ease-in-out infinite alternate-reverse;
}

@keyframes floatingGlow {

    0% {
        transform: translate(0, 0) scale(0.9);
    }

    50% {
        transform: translate(100px, -70px) scale(1.2);
    }

    100% {
        transform: translate(-60px, 100px) scale(1);
    }
}

/* ==========================================
   STREAMLIT TRANSPARENCY
========================================== */

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"],
.main {
    background: transparent !important;
}

[data-testid="stMain"] {
    position: relative;
    z-index: 1;
}

.main .block-container {
    max-width: 1200px;

    padding-top: 2rem;
    padding-bottom: 3rem;

    position: relative;
    z-index: 2;
}

/* ==========================================
   SIDEBAR
========================================== */

section[data-testid="stSidebar"] {
    background: rgba(8, 14, 32, 0.94) !important;

    border-right: 1px solid rgba(167, 139, 250, 0.3);

    position: relative;
    z-index: 3;
}

section[data-testid="stSidebar"] > div {
    background: transparent !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #D8B4FE !important;
    font-weight: 900 !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #E2E8F0 !important;
}

/* ==========================================
   SIDEBAR INFORMATION CARD
========================================== */

.sidebar-card {
    padding: 20px;

    border-radius: 16px;

    background: linear-gradient(
        135deg,
        rgba(124, 58, 237, 0.20),
        rgba(8, 145, 178, 0.15)
    );

    border: 1px solid rgba(167, 139, 250, 0.35);

    color: #FFFFFF !important;

    font-size: 14px;
    line-height: 1.8;

    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
}

.sidebar-card p {
    color: #FFFFFF !important;
    margin: 0;
}

section[data-testid="stSidebar"] hr {
    border-color: rgba(148, 163, 184, 0.2) !important;
}

/* ==========================================
   GENERAL TEXT
========================================== */

.stApp p,
.stApp label,
.stApp li {
    color: #E2E8F0;
}

h1, h2, h3 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

h2 {
    color: #C4B5FD !important;
}

/* ==========================================
   INPUT BOXES
========================================== */

.stTextArea textarea,
.stTextInput input {
    background: rgba(15, 23, 42, 0.95) !important;

    color: #FFFFFF !important;

    border: 1px solid #475569 !important;

    border-radius: 13px !important;

    font-size: 15px !important;

    transition: all 0.3s ease;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #94A3B8 !important;
    opacity: 1 !important;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border: 1px solid #A78BFA !important;

    box-shadow:
        0 0 15px rgba(139, 92, 246, 0.35) !important;
}

/* ==========================================
   DROPDOWN
========================================== */

.stSelectbox div[data-baseweb="select"] > div {
    background: #111C33 !important;

    border: 1px solid #475569 !important;

    border-radius: 12px !important;
}

.stSelectbox div[data-baseweb="select"] span {
    color: #FFFFFF !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"] {
    background: #111C33 !important;
}

div[data-baseweb="menu"] li {
    color: #FFFFFF !important;
}

/* ==========================================
   BUTTONS
========================================== */

.stButton > button {
    background: linear-gradient(
        100deg,
        #7C3AED,
        #4F46E5,
        #0891B2
    ) !important;

    background-size: 200% 200% !important;

    color: #FFFFFF !important;

    border: 1px solid rgba(255, 255, 255, 0.2) !important;

    border-radius: 13px !important;

    min-height: 48px;

    font-size: 15px !important;

    font-weight: 800 !important;

    box-shadow:
        0 5px 20px rgba(79, 70, 229, 0.25);

    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    transform: translateY(-3px);

    background-position: 100% 50% !important;

    border-color: #67E8F9 !important;

    box-shadow:
        0 8px 25px rgba(6, 182, 212, 0.35);
}

/* ==========================================
   DOWNLOAD BUTTON
========================================== */

.stDownloadButton > button {
    background: linear-gradient(
        100deg,
        #0891B2,
        #6366F1
    ) !important;

    color: #FFFFFF !important;

    border-radius: 13px !important;

    font-weight: 800 !important;

    transition: all 0.3s ease;
}

.stDownloadButton > button:hover {
    transform: translateY(-3px);
}

/* ==========================================
   ALERT BOX
========================================== */

.stAlert {
    background: rgba(30, 41, 75, 0.95) !important;

    border: 1px solid rgba(139, 92, 246, 0.35) !important;

    border-radius: 14px !important;
}

.stAlert p,
.stAlert span {
    color: #FFFFFF !important;
}

/* ==========================================
   EXPANDER
========================================== */

[data-testid="stExpander"] {
    background: rgba(15, 23, 42, 0.7) !important;

    border: 1px solid rgba(139, 92, 246, 0.3) !important;

    border-radius: 12px !important;
}

[data-testid="stExpander"] summary {
    color: #FFFFFF !important;
}

/* ==========================================
   DIVIDER
========================================== */

hr {
    border-color: rgba(148, 163, 184, 0.2) !important;
}

/* ==========================================
   RESPONSIVE DESIGN
========================================== */

@media (max-width: 768px) {

    .main .block-container {
        padding-top: 1rem;
    }

}

/* ==========================================
   ACCESSIBILITY
========================================== */

@media (prefers-reduced-motion: reduce) {

    .stApp,
    .stApp::before,
    .stApp::after {
        animation: none !important;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.markdown("# 📚 LearnMate AI")

st.sidebar.markdown(
    "### Your Smart Learning Companion"
)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div class="sidebar-card">
    ✨ Choose a study feature, enter your topic
    and generate learning materials!
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

st.sidebar.markdown("### 🕘 Chat History")

if st.sidebar.button(
    "🗑️ Clear History",
    use_container_width=True
):

    st.session_state.chat_history = []
    st.rerun()

if st.session_state.chat_history:

    for chat in reversed(st.session_state.chat_history):

        with st.sidebar.expander(chat["topic"][:45]):

            st.caption(chat["date"])
            st.write(chat["feature"])
            st.write(chat["answer"])

else:

    st.sidebar.caption("No previous conversations yet.")


# ==========================================
# 6. STUDY INPUT
# ==========================================

st.markdown("## 🎯 Start Learning")

topic = st.text_area(
    "Enter your topic or question:",
    placeholder="Example: Database Management System",
    height=110
)


# ==========================================
# 7. LANGUAGE SELECTION
# ==========================================

language = st.selectbox(
    "🌐 Choose Explanation Language:",
    ["English", "Tamil"]
)


# ==========================================
# 8. STUDY FEATURE
# ==========================================

study_option = st.selectbox(
    "📖 Choose Study Feature:",
    [
        "Detailed Explanation",
        "Short Notes",
        "Quiz Generator",
        "2-Mark Questions",
        "16-Mark Questions"
    ]
)


# ==========================================
# 9. GENERATE STUDY MATERIAL
# ==========================================

if st.button(
    "✨ Generate Study Material",
    use_container_width=True
):

    if not api_key:

        st.error(
            "Gemini API key not found. "
            "Please check your environment variables or Streamlit Secrets."
        )

    elif not topic.strip():

        st.warning(
            "Please enter a topic before generating."
        )

    else:

        try:

            client = genai.Client(api_key=api_key)

            # SHORT NOTES

            if study_option == "Short Notes":

                prompt = f"""
                Create short exam revision notes
                in simple {language}.

                Include:
                1. Important headings
                2. Key points
                3. Simple definitions
                4. Important examples

                Topic: {topic}
                """

            # QUIZ GENERATOR

            elif study_option == "Quiz Generator":

                prompt = f"""
                Create 5 multiple-choice questions
                about the following topic.

                Use simple {language}.

                For each question:
                1. Give one question.
                2. Provide four options (A, B, C, D).
                3. Give the correct answer.
                4. Give a short explanation.

                Topic: {topic}
                """

            # 2-MARK QUESTIONS

            elif study_option == "2-Mark Questions":

                prompt = f"""
                Generate 10 important 2-mark questions
                with answers about the given topic.

                Use simple {language}.

                Requirements:
                1. Number each question.
                2. Give a clear and short answer.
                3. Keep answers suitable for 2 marks.
                4. Include important definitions and concepts.

                Topic: {topic}
                """

            # 16-MARK QUESTIONS

            elif study_option == "16-Mark Questions":

                prompt = f"""
                Generate 3 important 16-mark questions
                with detailed answers about the given topic.

                Use simple {language}.

                Structure each answer with:
                1. Introduction
                2. Clear headings and subheadings
                3. Detailed explanation
                4. Important points
                5. Suitable examples
                6. Conclusion

                Make answers suitable for university examinations.
                Include diagrams or flowcharts in text form where useful.

                Topic: {topic}
                """

            # DETAILED EXPLANATION

            else:

                prompt = f"""
                Explain the following topic
                in simple {language}.

                Include:
                1. Introduction
                2. Simple explanation
                3. Real-world examples
                4. Summary

                Topic: {topic}
                """

            # GENERATE RESPONSE

            with st.spinner(
                "🤖 LearnMate AI is preparing your study material..."
            ):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            if response.text:

                answer = response.text

                st.success(
                    "Study material generated successfully!"
                )

                st.markdown("---")

                st.markdown(f"## 📖 {study_option}")

                st.markdown(answer)

                # DOWNLOAD

                st.download_button(
                    label="📥 Download Study Material",
                    data=answer,
                    file_name="LearnMate_Study_Material.txt",
                    mime="text/plain"
                )

                # SAVE CHAT HISTORY

                st.session_state.chat_history.append({
                    "topic": topic,
                    "answer": answer,
                    "feature": study_option,
                    "date": datetime.now().strftime(
                        "%d-%m-%Y %I:%M %p"
                    )
                })

            else:

                st.warning(
                    "No content was generated. Please try another topic."
                )

        except Exception as e:

            error_message = str(e).lower()

            if (
                "api key" in error_message
                or "api_key" in error_message
                or "401" in error_message
                or "403" in error_message
            ):

                st.error(
                    "Invalid or unauthorized API key. "
                    "Please check your API key settings."
                )

            elif (
                "quota" in error_message
                or "429" in error_message
            ):

                st.warning(
                    "API usage limit reached. Please try again later."
                )

            elif (
                "connection" in error_message
                or "timeout" in error_message
                or "network" in error_message
            ):

                st.error(
                    "Internet connection problem. Please check your network."
                )

            else:

                st.error(
                    "Something went wrong while generating content."
                )

                st.caption(f"Technical details: {e}")
