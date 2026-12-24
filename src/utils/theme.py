import base64
import os
import streamlit as st

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def _img_to_base64(path: str):
    if not path:
        return "", "image/jpeg"
    full_path = path if os.path.isabs(path) else os.path.join(PROJECT_ROOT, path)
    if not os.path.exists(full_path):
        return "", "image/jpeg"
    mime = "image/png" if full_path.lower().endswith(".png") else "image/jpeg"
    with open(full_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8"), mime


def apply_theme(bg_image_path: str = ""):
    """Applies landing_bg.png if provided, otherwise keeps light farmer green."""
    img_b64, mime = _img_to_base64(bg_image_path)

    if img_b64:
        bg_css = f"""
        background:
            linear-gradient(rgba(255, 255, 255, 0.45), rgba(241, 248, 233, 0.55)),
            url("data:{mime};base64,{img_b64}") center/cover no-repeat fixed !important;
        """
    else:
        bg_css = """
        background: linear-gradient(135deg, #e8f5e9 0%, #f1f8e9 100%) !important;
        """

    st.markdown(
        f"""
        <style>
        /* Completely hide Streamlit sidebar & collapse toggle */
        [data-testid="stSidebar"],
        [data-testid="stSidebarNav"],
        [data-testid="collapsedControl"],
        section[data-testid="stSidebar"] {{
            display: none !important;
        }}

        /* Background */
        .stApp {{
            {bg_css}
            color: #1b2e1e !important;
        }}

        /* Force dark, full-opacity text everywhere */
        .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
        .stApp p, .stApp span, .stApp label, .stApp li, .stApp small,
        [data-testid="stMarkdownContainer"] *,
        [data-testid="stCaptionContainer"] *,
        [data-testid="stMetricValue"],
        [data-testid="stMetricLabel"] {{
            color: #1b2e1e !important;
            opacity: 1 !important;
        }}

        /* Crisp white cards so text stays easy to read over the image */
        [data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: rgba(255, 255, 255, 0.94) !important;
            border: 1px solid #c8e6c9 !important;
            border-radius: 12px !important;
        }}
        [data-testid="stVerticalBlockBorderWrapper"] * {{
            color: #1b2e1e !important;
            opacity: 1 !important;
        }}

        /* Selectboxes, inputs & dropdown popovers */
        [data-baseweb="select"] > div,
        input, textarea,
        [data-baseweb="popover"],
        [data-baseweb="popover"] * {{
            background-color: #ffffff !important;
            color: #1b2e1e !important;
        }}

        /* Secondary buttons */
        .stButton > button {{
            background-color: #ffffff !important;
            color: #1b2e1e !important;
            border: 1px solid #c8e6c9 !important;
        }}

        /* Primary green button & colored risk banners */
        .stButton > button[kind="primary"] {{
            background-color: #2e7d32 !important;
            border-color: #2e7d32 !important;
        }}
        .stButton > button[kind="primary"] *,
        div[style*="background:#2E7D32"] *,
        div[style*="background:#F9A825"] *,
        div[style*="background:#C62828"] * {{
            color: #ffffff !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )