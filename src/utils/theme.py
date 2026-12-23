import base64
import os
import streamlit as st


def _img_to_base64(path: str) -> str:
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def apply_theme(bg_image_path: str = "assets/dashboard_bg.jpg"):
    img_b64 = _img_to_base64(bg_image_path)

    if img_b64:
        bg_css = f"""
        background:
            linear-gradient(rgba(241, 248, 233, 0.88), rgba(255, 253, 231, 0.88)),
            url("data:image/jpeg;base64,{img_b64}") center/cover no-repeat fixed !important;
        """
    else:
        bg_css = """
        background: linear-gradient(135deg, #f1f8e9 0%, #fffde7 100%) !important;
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

        /* Force consistent light agricultural background */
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

        /* Bordered cards */
        [data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: #ffffff !important;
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