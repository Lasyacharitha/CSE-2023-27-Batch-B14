import streamlit as st


def apply_theme():
    """Applies a clean light farmer green background and hides the sidebar."""
    st.markdown(
        """
        <style>
        /* Completely hide Streamlit sidebar & collapse toggle */
        [data-testid="stSidebar"],
        [data-testid="stSidebarNav"],
        [data-testid="collapsedControl"],
        section[data-testid="stSidebar"] {
            display: none !important;
        }

        /* Light farmer green background only (no image) */
        .stApp {
            background: linear-gradient(135deg, #e8f5e9 0%, #f1f8e9 100%) !important;
            color: #1b2e1e !important;
        }

        /* Force dark, full-opacity text everywhere */
        .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
        .stApp p, .stApp span, .stApp label, .stApp li, .stApp small,
        [data-testid="stMarkdownContainer"] *,
        [data-testid="stCaptionContainer"] *,
        [data-testid="stMetricValue"],
        [data-testid="stMetricLabel"] {
            color: #1b2e1e !important;
            opacity: 1 !important;
        }

        /* Bordered cards */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #ffffff !important;
            border: 1px solid #c8e6c9 !important;
            border-radius: 12px !important;
        }
        [data-testid="stVerticalBlockBorderWrapper"] * {
            color: #1b2e1e !important;
            opacity: 1 !important;
        }

        /* Selectboxes, inputs & dropdown popovers */
        [data-baseweb="select"] > div,
        input, textarea,
        [data-baseweb="popover"],
        [data-baseweb="popover"] * {
            background-color: #ffffff !important;
            color: #1b2e1e !important;
        }

        /* Secondary buttons */
        .stButton > button {
            background-color: #ffffff !important;
            color: #1b2e1e !important;
            border: 1px solid #c8e6c9 !important;
        }

        /* Primary green button & colored risk banners */
        .stButton > button[kind="primary"] {
            background-color: #2e7d32 !important;
            border-color: #2e7d32 !important;
        }
        .stButton > button[kind="primary"] *,
        div[style*="background:#2E7D32"] *,
        div[style*="background:#F9A825"] *,
        div[style*="background:#C62828"] * {
            color: #ffffff !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )