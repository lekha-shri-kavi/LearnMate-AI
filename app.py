
import streamlit as st
import os
from datetime import datetime
from dotenv import load_dotenv
from google import genai

# ==========================================
# 1. LOAD API KEY
# ==========================================

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LearnMate AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 3. SESSION STATE
# ==========================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ==========================================
# 4. PROFESSIONAL UI DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            #34206b 0%,
            transparent 35%
        ),
        linear-gradient(
            135deg,
            #10172A,
            #171638,
            #28134E
        );

    color: #F8FAFC;
}

/* Main content */
.main .block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* All normal text */
.stApp p,
.stApp label,
.stApp li,
.stApp .stMarkdown {
    color: #F1F5F9;
}

/* Main headings */
h1 {
    color: #FFFFFF !important;
    font-weight: 900 !important;
    text-align: center;
    letter-spacing: 1px;
    text-shadow: 0 0 18px rgba(155, 93, 229, 0.65);
}

h2, h3 {
    color: #C4B5FD !important;
    font-weight: 800 !important;
}

/* Welcome banner */
.hero {
    background: linear-gradient(
        120deg,
        #5426A8,
        #762CE8,
        #087EA4
    );
    padding: 35px 20px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.35);
}

.hero h1 {
    color: white !important;
    font-size: 42px;
    margin-bottom: 10px;
}

.hero p {
    color: #F0F9FF !important;
    font-size: 17px;
    font-weight: 600;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #11152D,
        #241044,
        #30145A
    );
    border-right: 1px solid #7048A8;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {
    color: #F8FAFC !important;
    font-weight: 600;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #D8B4FE !important;
    font-weight: 900 !important;
}

/* Input boxes */
.stTextArea textarea,
.stTextInput input {
    background-color: #F8FAFC !important;
    color: #172033 !important;
    border: 2px solid #9B5DE5 !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
}

.stTextArea textarea::placeholder {
    color: #64748B !important;
}

/* Dropdown */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #F8FAFC !important;
    color: #172033 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #7B2FF7,
        #00B4D8
    ) !important;

    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 900 !important;
    min-height: 45px;
    box-shadow: 0 4px 15px rgba(123, 47, 247, 0.35);
    transition: 0.3s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 22px rgba(0, 180, 216, 0.5);
    border: 1px solid #FFFFFF !important;
}

/* Download button */
.stDownloadButton > button {
    background: linear-gradient(
        90deg,
        #0891B2,
        #7B2FF7
    ) !important;
    color: white !important;
    font-weight: 900 !important;
    border-radius: 12px !important;
}

/* Expander */
.streamlit-expanderHeader {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* Dividers */
hr {
    border-color: #7650A8 !important;
}

/* Alerts */
.stAlert {
    border-radius: 12px;
}

/* Footer */
.footer {
    text-align: center;
    color: #CBD5E1;
    font-weight: 600;
    padding: 20px;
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

st.sidebar.info(
    "Choose a study feature, enter your topic "
    "and generate learning materials!"
)

st.sidebar.markdown("---")

st.sidebar.markdown("### 🕘 Chat History")

if st.sidebar.button("🗑️ Clear History", use_container_width=True):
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
# 6. WELCOME BANNER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>📚 LearnMate AI</h1>
    <p>Your Personal AI Study Assistant</p>
    <p>✨ Learn Smarter | Prepare Better | Achieve More 🚀</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 7. STUDY INPUT
# ==========================================

st.markdown("## 🎯 Start Learning")

topic = st.text_area(
    "Enter your topic or question:",
    placeholder="Example: Database Management System",
    height=110
)


# ==========================================
# 8. LANGUAGE SELECTION
# ==========================================

language = st.selectbox(
    "🌐 Choose Explanation Language:",
    ["English", "Tamil"]
)


# ==========================================
# 9. STUDY FEATURE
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
# 10. GENERATE STUDY MATERIAL
# ==========================================

if st.button(
    "✨ Generate Study Material",
    use_container_width=True
):

    if not api_key:

        st.error(
            "Gemini API key not found. "
            "Please check your .env file."
        )

    elif not topic.strip():

        st.warning("Please enter a topic before generating.")

    else:

        try:

            client = genai.Client(api_key=api_key)

            # Short Notes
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

            # Quiz Generator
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

            # 2-Mark Questions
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

            # 16-Mark Questions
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

                Make the answers suitable for university examinations.
                Include diagrams or flowcharts in text form where useful.

                Topic: {topic}
                """

            # Detailed Explanation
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

            # Generate response
            with st.spinner(
                "🤖 LearnMate AI is preparing your study material..."
            ):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            # Check response
            if response.text:

                answer = response.text

                st.success("Study material generated successfully!")

                st.markdown("---")

                st.markdown(
                    f"## 📖 {study_option}"
                )

                st.markdown(answer)

                # Download
                st.download_button(
                    label="📥 Download Study Material",
                    data=answer,
                    file_name="LearnMate_Study_Material.txt",
                    mime="text/plain"
                )

                # Save chat history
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
                    "No content was generated. "
                    "Please try another topic."
                )

        # Error handling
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
                    "Please check your .env file."
                )

            elif (
                "quota" in error_message
                or "429" in error_message
            ):

                st.warning(
                    "API usage limit reached. "
                    "Please try again later."
                )

            elif (
                "connection" in error_message
                or "timeout" in error_message
                or "network" in error_message
            ):

                st.error(
                    "Internet connection problem. "
                    "Please check your network."
                )

            else:

                st.error(
                    "Something went wrong while generating content."
                )

                st.caption(f"Technical details: {e}")


# ==========================================
# 11. FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div class="footer">
    📚 LearnMate AI |
    Made with ❤️ using Python, Streamlit and Google Gemini
</div>
""", unsafe_allow_html=True)
