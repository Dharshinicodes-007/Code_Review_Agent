
import streamlit as st
from workflow.graph import code_review_graph


@st.cache_data(ttl=3600, show_spinner=False)
def analyze_code(language, code):
    """
    Analyze code using all three agents.

    Results are cached for one hour.
    Identical inputs reuse the cached results.
    """

    result = code_review_graph.invoke({
        "language": language,
        "code": code
    })

    return result
