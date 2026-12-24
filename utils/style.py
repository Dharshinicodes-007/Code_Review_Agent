
import streamlit as st


def apply_custom_style():

    st.markdown(
        """
        <style>

        /* Main application background */
        .stApp {
            background-color: #F5F0FF !important;
            color: #35264F !important;
            color-scheme: light;
        }

        /* Main content area */
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }

        /* Main headings */
        h1, h2, h3 {
            color: #49336F !important;
            font-weight: 700 !important;
        }

        /* Paragraphs and labels */
        .stMarkdown p,
        .stText,
        .stCaption,
        .stSelectbox label,
        .stTextArea label,
        .stTextInput label {
            color: #51416D !important;
        }

        /* Regular buttons */
        .stButton > button {
            background-color: #7653B8 !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 0.55rem 1.2rem !important;
            font-weight: 600 !important;
            min-height: 44px !important;
            transition: 0.2s ease-in-out;
        }

        /* Ensure button text is white */
        .stButton > button *,
        .stButton > button p,
        .stButton > button span {
            color: #FFFFFF !important;
        }

        .stButton > button:hover {
            background-color: #5E3D9B !important;
            color: #FFFFFF !important;
            border: none !important;
        }

        /* Navigation links */
        .stPageLink a {
            background-color: #7653B8 !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
            min-height: 44px !important;
            transition: 0.2s ease-in-out;
        }

        /* Navigation text visibility */
        .stPageLink a *,
        .stPageLink a p,
        .stPageLink a span {
            color: #FFFFFF !important;
        }

        .stPageLink a:hover {
            background-color: #5E3D9B !important;
            color: #FFFFFF !important;
        }

        /* Download buttons */
        .stDownloadButton > button {
            background-color: #7653B8 !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
            min-height: 44px !important;
        }

        .stDownloadButton > button *,
        .stDownloadButton > button p,
        .stDownloadButton > button span {
            color: #FFFFFF !important;
        }

        .stDownloadButton > button:hover {
            background-color: #5E3D9B !important;
            color: #FFFFFF !important;
        }

        /* Code input area */
        .stTextArea textarea {
            background-color: #FFFFFF !important;
            color: #35264F !important;
            border: 1px solid #D8C8F0 !important;
            border-radius: 10px !important;
        }

        /* Select box */
        .stSelectbox div[data-baseweb="select"] {
            background-color: #FFFFFF !important;
            border-radius: 8px !important;
        }

        /* Text input fields */
        .stTextInput input {
            background-color: #FFFFFF !important;
            color: #35264F !important;
            border-radius: 8px !important;
        }

        /* Expanders */
        [data-testid="stExpander"] {
            background-color: #FFFFFF !important;
            border: 1px solid #E3D8F5 !important;
            border-radius: 10px !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #EDE4FA !important;
        }

        /* Cards and containers */
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #E3D8F5 !important;
            border-radius: 12px !important;
        }

        /* Horizontal divider */
        hr {
            border-color: #D8C8F0 !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
