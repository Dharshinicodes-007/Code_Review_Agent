
import streamlit as st
import re

from utils.style import apply_custom_style
from utils.analyzer import analyze_code


# Page configuration
st.set_page_config(
    page_title="Code Input",
    page_icon="💻",
    layout="wide"
)

apply_custom_style()


# Compact layout styling
st.markdown("""
<style>
.block-container {
    padding-top: 0.8rem !important;
    padding-bottom: 0.8rem !important;
    max-width: 1250px;
}

h1 {
    margin-bottom: 0.1rem !important;
    font-size: 2rem !important;
}

h2, h3 {
    margin-bottom: 0.3rem !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.5rem;
}

.stTextArea textarea {
    min-height: 200px !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    padding: 12px !important;
}
</style>
""", unsafe_allow_html=True)


# Initialize session state
if "selected_language" not in st.session_state:
    st.session_state.selected_language = "Python"

if "code_input" not in st.session_state:
    st.session_state.code_input = ""


# Available programming languages
languages = [
    "Python", "Java", "JavaScript", "C", "C++",
    "C#", "Go", "PHP", "TypeScript", "Other"
]


# Demo code
demo_code = """def divide(a, b):
    return a / b

print(divide(10, 0))"""


# Button callbacks
def load_demo():
    st.session_state.selected_language = "Python"
    st.session_state.code_input = demo_code


def clear_code():
    st.session_state.code_input = ""


# Generic source code validation
def validate_code(language, code):

    if not code or not code.strip():
        return False, "Please enter your source code."

    code = code.strip()

    # Reject only numbers
    if re.fullmatch(r"[\d\s.]+", code):
        return False, (
            "Invalid input. Please enter programming code, "
            "not numbers only."
        )

    # Reject only special characters
    if not re.search(r"[A-Za-z0-9]", code):
        return False, (
            "Invalid input. Please enter valid programming code, "
            "not special characters only."
        )

    # Common programming code indicators
    code_indicators = [
        r"[=;{}()\[\]<>]",
        r"\b(def|class|function|return|import|from|"
        r"print|console|const|let|var|int|float|double|"
        r"char|void|public|private|static|if|else|for|"
        r"while|switch|case|break|continue|func|package|"
        r"echo|include|new|try|catch)\b"
    ]

    looks_like_code = any(
        re.search(pattern, code, re.IGNORECASE)
        for pattern in code_indicators
    )

    if not looks_like_code:
        return False, (
            "Invalid input. This does not appear to be source code. "
            "Please enter valid programming code."
        )

    return True, ""


# Page heading
st.title("💻 Code Analysis Workspace")

st.caption(
    "Submit your source code for intelligent AI-powered analysis."
)


# Main input container
with st.container(border=True):

    # 1. Language selection
    st.subheader("1. Select Programming Language")

    col1, col2, col3 = st.columns(
        [2, 1, 1],
        gap="small"
    )

    with col1:
        st.selectbox(
            "Programming Language",
            languages,
            key="selected_language"
        )

    with col2:
        st.write("")
        st.button(
            "✨ Try Demo",
            on_click=load_demo,
            use_container_width=True
        )

    with col3:
        st.write("")
        st.button(
            "🗑️ Clear Code",
            on_click=clear_code,
            use_container_width=True
        )

    st.divider()

    # 2. Source code section
    st.subheader("2. Enter Your Source Code")

    st.caption(
        "Type or paste your code below. "
        "Click Analyze Code to start the three-agent review."
    )

    # Two-column layout
    code_col, action_col = st.columns(
        [1.5, 1],
        gap="large",
        vertical_alignment="top"
    )

    # LEFT COLUMN - Code text area
    with code_col:

        st.text_area(
            "Type or paste your code here",
            height=200,
            key="code_input",
            placeholder="Start typing or paste your source code..."
        )

    # RIGHT COLUMN - Analyze button and messages
    with action_col:

        # Align button with the top of the text area
        st.markdown(
            "<div style='height: 2.7rem;'></div>",
            unsafe_allow_html=True
        )

        analyze_clicked = st.button(
            "🚀 Analyze Code",
            type="primary",
            use_container_width=True
        )

        status_placeholder = st.empty()


# Run analysis
if analyze_clicked:

    code = st.session_state.code_input
    language = st.session_state.selected_language

    # Validate before calling Gemini API
    is_valid, validation_message = validate_code(
        language,
        code
    )

    if not is_valid:

        status_placeholder.error(
            f"❌ {validation_message}"
        )

    else:

        try:
            # Loading messages below Analyze button
            with status_placeholder.container():

                with st.spinner("⏳ Analyzing your code..."):

                    st.write(
                        "🔍 Reviewer Agent is checking code quality."
                    )

                    st.write(
                        "🐞 Bug Finder Agent is checking possible bugs."
                    )

                    st.write(
                        "📝 Documentation Writer is preparing explanations."
                    )

                    result = analyze_code(language, code)

            # Save analysis results
            st.session_state.analysis_results = result
            st.session_state.analyzed_code = code
            st.session_state.analyzed_language = language

            # Navigate to Analysis page
            st.switch_page("pages/2_Analysis.py")

        except Exception as error:

            error_message = str(error).upper()

            if (
                "429" in error_message
                or "RESOURCE_EXHAUSTED" in error_message
            ):

                status_placeholder.error(
                    "❌ Gemini API quota exceeded. "
                    "Please wait before trying again."
                )

            elif (
                "503" in error_message
                or "UNAVAILABLE" in error_message
            ):

                status_placeholder.warning(
                    "⚠️ Gemini is temporarily unavailable. "
                    "Please try again later."
                )

            else:

                status_placeholder.error(
                    f"❌ Analysis failed: {error}"
                )
