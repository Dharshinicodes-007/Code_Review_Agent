
import streamlit as st
from utils.style import apply_custom_style

# Page configuration
st.set_page_config(
    page_title="Code Review Agent Team",
    page_icon="🔍",
    layout="wide"
)

# Apply custom theme
apply_custom_style()

# Home page styling
st.markdown("""
<style>
.block-container {
    padding-top: 1.2rem !important;
    padding-bottom: 1.5rem !important;
    max-width: 1250px;
}

h1, h2, h3 {
    color: #49336F !important;
}

h1 {
    font-size: 2.4rem !important;
    margin-bottom: 0.1rem !important;
}

.stMarkdown p {
    line-height: 1.5;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #DED0F2 !important;
    border-radius: 14px !important;
    background-color: rgba(255, 255, 255, 0.45);
    padding: 10px;
}

/* Equal height for the two main cards */
.st-key-welcome_card,
.st-key-how_card {
    min-height: 350px;
    box-sizing: border-box;
}

.agent-heading {
    color: #49336F;
    font-size: 1.15rem;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# Main heading
st.title("🔍 Code Review Agent Team")
st.caption("Your AI-powered programming assistant")


# Main layout
left_col, right_col = st.columns(
    [1, 1],
    gap="large"
)


# Welcome section
with left_col:

    with st.container(border=True, key="welcome_card"):

        st.subheader("👋 Welcome!")

        st.write(
            "Analyze your source code using three specialist AI agents. "
            "Get code quality feedback, bug detection, and documentation "
            "in one place."
        )

        st.markdown("### 🚀 Get Started")

        st.caption(
            "Choose a programming language, enter your source code, "
            "and get AI-powered code review results."
        )

        st.page_link(
            "pages/1_Code_Input.py",
            label="Start Code Review",
            icon="💻",
            use_container_width=True
        )


# How it works section
with right_col:

    with st.container(border=True, key="how_card"):

        st.subheader("⚙️ How It Works")

        st.markdown("**1. 💻 Submit Code**")
        st.caption("Select a language and enter your code.")

        st.markdown("**2. 📝 Code Review**")
        st.caption("Check readability and coding quality.")

        st.markdown("**3. 🐞 Bug Detection**")
        st.caption("Identify possible bugs and logical errors.")

        st.markdown("**4. 📚 Documentation**")
        st.caption("Get code explanations and documentation.")


# Agent section
st.divider()

st.subheader("🤖 Meet Your AI Agents")

agent1, agent2, agent3 = st.columns(
    3,
    gap="medium"
)

with agent1:
    with st.container(border=True):

        st.markdown(
            '<div class="agent-heading">📝 Reviewer Agent</div>',
            unsafe_allow_html=True
        )

        st.write(
            "Evaluates readability, naming conventions, "
            "maintainability, and coding best practices."
        )

with agent2:
    with st.container(border=True):

        st.markdown(
            '<div class="agent-heading">🐞 Bug Finder Agent</div>',
            unsafe_allow_html=True
        )

        st.write(
            "Identifies potential bugs, logical errors, "
            "severity levels, and suggested fixes."
        )

with agent3:
    with st.container(border=True):

        st.markdown(
            '<div class="agent-heading">📚 Documentation Writer</div>',
            unsafe_allow_html=True
        )

        st.write(
            "Explains code functionality and generates "
            "useful documentation and docstrings."
        )


# Project information
st.divider()

st.info(
    "All three specialist agents are coordinated using LangGraph. "
    "Google Gemini generates the AI responses, and their results "
    "are combined into one final report."
)


# Footer
st.markdown(
    """
    <div style="
        text-align: center;
        color: #76658F;
        padding: 12px;
        font-size: 0.9rem;
    ">
        Code Review Agent Team | Powered by Google Gemini,
        LangGraph, and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
