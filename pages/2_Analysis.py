
import streamlit as st
import re
from utils.style import apply_custom_style

# Page configuration
st.set_page_config(
    page_title="Code Analysis",
    page_icon="📊",
    layout="wide"
)

apply_custom_style()

# Compact layout styling
st.markdown("""
<style>
.block-container {
    padding-top: 0.8rem !important;
    padding-bottom: 1rem !important;
    max-width: 1250px;
}

h1 {
    margin-bottom: 0.1rem !important;
    font-size: 2.1rem !important;
}

h2, h3 {
    margin-bottom: 0.3rem !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #DED0F2 !important;
    border-radius: 12px !important;
    padding: 12px !important;
}

div[data-testid="stHorizontalBlock"] {
    gap: 0.8rem;
}

.stMarkdown p {
    line-height: 1.6;
}

div[data-testid="stMetric"] {
    background-color: rgba(255, 255, 255, 0.8);
    border: 1px solid #E3D8F5;
    padding: 12px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# Page heading
st.title("📊 Code Analysis")

st.caption(
    "Explore the findings from your three specialist AI agents."
)

# AI accuracy disclaimer
st.caption(
    "Note: AI-generated results may not always be fully accurate. "
    "Please verify the findings before making changes to your code."
)

# Retrieve analysis results
results = st.session_state.get("analysis_results")


if results:

    # Top navigation
    nav1, nav2 = st.columns(2, gap="medium")

    with nav1:
        st.page_link(
            "pages/1_Code_Input.py",
            label="Analyze More Code",
            icon="💻",
            use_container_width=True
        )

    with nav2:
        st.page_link(
            "pages/3_Final_Report.py",
            label="View Final Report",
            icon="📄",
            use_container_width=True
        )

    # Analysis information
    st.divider()

    language = st.session_state.get(
        "analyzed_language", "Unknown"
    )

    st.metric(
        "Programming Language",
        language
    )

    # Retrieve reviewer result
    review = results.get(
        "review_result",
        "No review available."
    )

    # Extract code quality score
    score_match = re.search(
        r"Code Quality Score\s*[:\n]*\s*"
        r"(?:Score\s*:\s*)?(\d{1,3})\s*/\s*100",
        str(review),
        re.IGNORECASE
    )

    quality_score = None

    if score_match:
        extracted_score = int(score_match.group(1))

        if 0 <= extracted_score <= 100:
            quality_score = extracted_score

    # Display code quality score
    st.divider()
    st.subheader("🏆 Code Quality Score")

    if quality_score is not None:

        if quality_score >= 85:
            score_label = "Excellent"
        elif quality_score >= 70:
            score_label = "Good"
        elif quality_score >= 50:
            score_label = "Needs Improvement"
        else:
            score_label = "Poor"

        st.metric(
            "AI-Based Code Quality Score",
            f"{quality_score}/100",
            score_label
        )

        st.progress(quality_score / 100)

    else:
        st.info(
            "Code quality score is unavailable. "
            "Please check the Reviewer Agent result."
        )

    # Reviewer Agent
    with st.container(border=True):

        st.subheader("📝 Reviewer Agent")

        st.caption(
            "Code quality, readability, and maintainability"
        )

        st.markdown(review)

    # Bug Finder Agent
    with st.container(border=True):

        st.subheader("🐞 Bug Finder Agent")

        st.caption(
            "Potential bugs, logical errors, and suggested fixes"
        )

        st.markdown(
            results.get(
                "bug_result",
                "No bug analysis available."
            )
        )

    # Documentation Writer Agent
    with st.container(border=True):

        st.subheader("📚 Documentation Writer Agent")

        st.caption(
            "Code explanations and generated documentation"
        )

        st.markdown(
            results.get(
                "documentation_result",
                "No documentation available."
            )
        )

    # Bottom navigation
    st.divider()

    st.subheader("Continue Exploring")

    st.page_link(
        "pages/3_Final_Report.py",
        label="View Complete Final Report",
        icon="📄",
        use_container_width=True
    )

else:

    st.info(
        "No analysis results available yet. "
        "Submit code to begin."
    )

    st.page_link(
        "pages/1_Code_Input.py",
        label="Go to Code Input",
        icon="💻",
        use_container_width=True
    )
