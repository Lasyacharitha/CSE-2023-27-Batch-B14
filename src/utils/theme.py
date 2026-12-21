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
        .stApp {{
            background-image:
                linear-gradient(180deg, rgba(255,255,255,0.28) 0%, rgba(255,255,255,0.18) 55%, rgba(10,55,20,0.45) 100%),
                url("data:image/jpeg;base64,{img_b64}");
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }}
        """
    else:
        bg_css = """
        .stApp {
            background:
                radial-gradient(circle at 12% 20%, rgba(165, 214, 167, 0.55) 0%, transparent 40%),
                radial-gradient(circle at 88% 12%, rgba(255, 245, 157, 0.50) 0%, transparent 38%),
                linear-gradient(135deg, #E8F5E9 0%, #F1F8E9 50%, #DCEDC8 100%) !important;
            background-attachment: fixed !important;
        }
        """

    st.markdown(
        f"""
        <style>
        /* Hide default Streamlit sidebar & header bar */
        [data-testid="stSidebar"] {{display: none !important;}}
        [data-testid="collapsedControl"] {{display: none !important;}}
        header[data-testid="stHeader"] {{background: transparent !important;}}

        {bg_css}

        /* Frosted glass card containers */
        div[data-testid="stVerticalBlockBorderWrapper"] {{
            background: rgba(255, 255, 255, 0.84) !important;
            backdrop-filter: blur(14px) !important;
            -webkit-backdrop-filter: blur(14px) !important;
            border: 1.5px solid rgba(46, 125, 50, 0.25) !important;
            border-radius: 22px !important;
            padding: 18px 22px !important;
            box-shadow: 0 10px 30px rgba(0, 45, 15, 0.14) !important;
            transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        }}
        div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
            transform: translateY(-4px) !important;
            box-shadow: 0 14px 36px rgba(0, 45, 15, 0.22) !important;
            border-color: rgba(27, 94, 32, 0.50) !important;
        }}

        /* Pill primary buttons (emerald gradient like reference) */
        button[kind="primary"] {{
            background: linear-gradient(90deg, #1B5E20 0%, #2E7D32 100%) !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 999px !important;
            font-weight: 700 !important;
            font-size: 16px !important;
            padding: 10px 24px !important;
            box-shadow: 0 6px 16px rgba(27, 94, 32, 0.30) !important;
        }}
        button[kind="primary"]:hover {{
            background: linear-gradient(90deg, #144917 0%, #1B5E20 100%) !important;
            transform: translateY(-1px) !important;
        }}

        /* Pill secondary buttons (outlined white frosted) */
        button[kind="secondary"] {{
            background: rgba(255, 255, 255, 0.90) !important;
            color: #1B5E20 !important;
            border: 1.5px solid #2E7D32 !important;
            border-radius: 999px !important;
            font-weight: 700 !important;
            font-size: 15px !important;
        }}
        button[kind="secondary"]:hover {{
            background: #E8F5E9 !important;
        }}

        /* Clean radio buttons inside language card */
        div[data-testid="stRadio"] label {{
            font-size: 18px !important;
            font-weight: 600 !important;
            color: #1B3B1E !important;
            padding: 4px 0 !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )