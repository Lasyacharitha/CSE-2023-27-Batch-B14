import json
import os
import sys
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.i18n.ui_text import get_ui
from src.utils.session_defaults import (
    init_shared_state,
    sync_crop_from_widget,
    sync_qty_from_widget,
)
from src.utils.theme import apply_theme
from src.utils.voice_helper import render_page_voice_guide

st.set_page_config(
    page_title="AgriWaste AI",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "started" not in st.session_state:
    st.session_state["started"] = False
if "nav_tab" not in st.session_state:
    st.session_state["nav_tab"] = "home"

# Show landing_bg.jpg only on the first Landing Page; keep Dashboard light farmer green
if not st.session_state["started"]:
    apply_theme("assets/landing_bg.png")
else:
    apply_theme("")

init_shared_state()

with open("src/i18n/translations.json", "r", encoding="utf-8") as f:
    TRANSLATIONS = json.load(f)

LANG_OPTIONS = {
    "en": "English",
    "te": "తెలుగు",
    "hi": "हिन्दी",
    "kn": "ಕನ್ನಡ",
    "ta": "தமிழ்",
}

qp = st.query_params
if "lang" in qp and qp["lang"] in TRANSLATIONS:
    st.session_state["lang"] = qp["lang"]
elif "lang" not in st.session_state:
    st.session_state["lang"] = "en"

lang = st.session_state["lang"]
t = TRANSLATIONS[lang]
ui = get_ui(lang)

CROP_ICONS = {
    "Tomato": "🍅", "Onion": "🧅", "Potato": "🥔", "Banana": "🍌", "Mango": "🥭",
    "Grapes": "🍇", "Apple": "🍎", "Chilli": "🌶️", "Brinjal": "🍆", "Cabbage": "🥬",
    "Carrot": "🥕", "Rice": "🌾", "Wheat": "🌿", "Groundnut": "🥜", "Cotton": "☁️",
}

# ==============================================================================
# VIEW 1: LANDING PAGE (with landing_bg.jpg, top nav buttons + voice)
# ==============================================================================
if not st.session_state["started"]:
    active_tab = st.session_state["nav_tab"]
    nav_brand, nav1, nav2, nav3, nav4, nav5 = st.columns([2.2, 1, 1, 1.3, 1, 1])

    with nav_brand:
        st.markdown(f"### 🌾 **{ui['brand']}**")
    with nav1:
        if st.button(ui["nav_home"], type="primary" if active_tab == "home" else "secondary", use_container_width=True, key="nav_home"):
            st.session_state["nav_tab"] = "home"
            st.rerun()
    with nav2:
        if st.button(ui["nav_about"], type="primary" if active_tab == "about" else "secondary", use_container_width=True, key="nav_about"):
            st.session_state["nav_tab"] = "about"
            st.rerun()
    with nav3:
        if st.button(ui["nav_how"], type="primary" if active_tab == "how" else "secondary", use_container_width=True, key="nav_how"):
            st.session_state["nav_tab"] = "how"
            st.rerun()
    with nav4:
        if st.button(ui["nav_features"], type="primary" if active_tab == "features" else "secondary", use_container_width=True, key="nav_features"):
            st.session_state["nav_tab"] = "features"
            st.rerun()
    with nav5:
        if st.button(ui["nav_contact"], type="primary" if active_tab == "contact" else "secondary", use_container_width=True, key="nav_contact"):
            st.session_state["nav_tab"] = "contact"
            st.rerun()

    st.write("")

    if active_tab == "home":
        home_voice = (
            f"{ui['brand']}. {ui['hero_title'].replace('<br>', ' ')}. {ui['hero_desc']} "
            f"{ui['choose_lang']}. {ui['get_started']}. "
            f"{ui['feat1_t']}: {ui['feat1_d']} "
            f"{ui['feat2_t']}: {ui['feat2_d']} "
            f"{ui['feat3_t']}: {ui['feat3_d']} "
            f"{ui['feat4_t']}: {ui['feat4_d']}"
        )
        render_page_voice_guide(home_voice, lang, key_prefix="main_home")
        st.write("")

        hero_l, hero_r = st.columns([1.45, 1])
        with hero_l:
            st.markdown(
                f"<span style='background:#c8e6c9; color:#1b5e20; padding:6px 14px; "
                f"border-radius:20px; font-size:13px; font-weight:600;'>"
                f"{ui['badge']}</span>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f"<h1 style='font-size:42px; line-height:1.18; margin-top:16px;'>"
                f"{ui['hero_title']}</h1>",
                unsafe_allow_html=True,
            )
            st.write(ui["hero_desc"])
            st.write("")
            if st.button(ui["learn_more"], key="btn_learn_more"):
                st.session_state["nav_tab"] = "about"
                st.rerun()

        with hero_r:
            with st.container(border=True):
                st.markdown(f"#### 🌐 {ui['choose_lang']}")
                lang_keys = list(LANG_OPTIONS.keys())
                chosen_lang = st.radio(
                    "Language",
                    lang_keys,
                    index=lang_keys.index(lang),
                    format_func=lambda x: LANG_OPTIONS[x],
                    label_visibility="collapsed",
                    key="landing_lang_radio",
                )
                if chosen_lang != lang:
                    st.session_state["lang"] = chosen_lang
                    st.query_params["lang"] = chosen_lang
                    st.rerun()

                st.write("")
                if st.button(ui["get_started"], type="primary", use_container_width=True, key="btn_get_started"):
                    st.session_state["started"] = True
                    st.rerun()

        st.write("")
        f1, f2, f3, f4 = st.columns(4)
        with f1:
            with st.container(border=True):
                st.markdown(f"**📈 {ui['feat1_t']}**")
                st.caption(ui["feat1_d"])
        with f2:
            with st.container(border=True):
                st.markdown(f"**⚛️ {ui['feat2_t']}**")
                st.caption(ui["feat2_d"])
        with f3:
            with st.container(border=True):
                st.markdown(f"**🌱 {ui['feat3_t']}**")
                st.caption(ui["feat3_d"])
        with f4:
            with st.container(border=True):
                st.markdown(f"**🌐 {ui['feat4_t']}**")
                st.caption(ui["feat4_d"])

    elif active_tab == "about":
        render_page_voice_guide(f"{ui['about_title']}. {ui['about_body']}", lang, key_prefix="main_about")
        with st.container(border=True):
            st.subheader(f"ℹ️ {ui['about_title']}")
            st.write(ui["about_body"])

    elif active_tab == "how":
        how_voice = f"{ui['how_title']}. " + " ".join(s.replace("*", "") for s in ui["how_steps"])
        render_page_voice_guide(how_voice, lang, key_prefix="main_how")
        with st.container(border=True):
            st.subheader(f"⚙️ {ui['how_title']}")
            for step in ui["how_steps"]:
                st.write(step)

    elif active_tab == "features":
        feat_voice = f"{ui['features_title']}. " + " ".join(s.replace("*", "") for s in ui["features_list"])
        render_page_voice_guide(feat_voice, lang, key_prefix="main_features")
        with st.container(border=True):
            st.subheader(f"✨ {ui['features_title']}")
            for item in ui["features_list"]:
                st.write(item)

    elif active_tab == "contact":
        contact_voice = f"{ui['contact_title']}. {ui['contact_body']} {ui['contact_email']}. {ui['contact_loc']}."
        render_page_voice_guide(contact_voice, lang, key_prefix="main_contact")
        with st.container(border=True):
            st.subheader(f"📩 {ui['contact_title']}")
            st.write(ui["contact_body"])
            st.write(f"- **{ui['contact_email']}**")
            st.write(f"- **{ui['contact_loc']}**")

# ==============================================================================
# VIEW 2: DASHBOARD (Global Persistent Crop Selector + 5 Tool Cards + Voice)
# ==============================================================================
else:
    top_l, top_r = st.columns([1.6, 5])
    with top_l:
        if st.button(ui["back_home"], use_container_width=True, key="btn_back_home"):
            st.session_state["started"] = False
            st.session_state["nav_tab"] = "home"
            st.rerun()

    st.markdown(
        f"<h1 style='text-align:center; margin-bottom:0;'>🌾 {ui['brand']}</h1>"
        f"<p style='text-align:center; font-size:18px; margin-top:4px;'>{ui['dash_sub']}</p>",
        unsafe_allow_html=True,
    )

    cur_crop_name = t["crops"].get(st.session_state["crop_type"], st.session_state["crop_type"])
    cur_qty = st.session_state["quantity_kg"]
    dash_voice = (
        f"{ui['brand']}. {ui['dash_sub']}. "
        f"{ui['crop_bar_title']}. {ui['selected_crop']}: {cur_crop_name}. "
        f"{ui['harvest_qty']}: {cur_qty} kg. "
        f"{ui['open_prompt']} "
        f"{ui['tool1_t']}: {ui['tool1_d']} "
        f"{ui['tool2_t']}: {ui['tool2_d']} "
        f"{ui['tool3_t']}: {ui['tool3_d']} "
        f"{ui['tool4_t']}: {ui['tool4_d']} "
        f"{ui['tool5_t']}: {ui['tool5_d']}"
    )
    render_page_voice_guide(dash_voice, lang, key_prefix="dashboard")
    st.write("")

    crop_keys = list(CROP_ICONS.keys())
    with st.container(border=True):
        st.markdown(f"### 🌱 {ui['crop_bar_title']}")
        g1, g2 = st.columns([2, 1.5])
        with g1:
            st.selectbox(
                ui["crop_label"],
                crop_keys,
                index=crop_keys.index(st.session_state["crop_type"]),
                format_func=lambda x: f"{CROP_ICONS[x]} {t['crops'].get(x, x)}",
                key="widget_crop_type",
                on_change=sync_crop_from_widget,
            )
        with g2:
            st.number_input(
                ui["qty_label"],
                min_value=50,
                max_value=5000,
                step=50,
                value=int(st.session_state["quantity_kg"]),
                key="widget_quantity_kg",
                on_change=sync_qty_from_widget,
            )

    st.write("")
    st.markdown(f"**{ui['open_prompt']}**")

    row1_col1, row1_col2 = st.columns(2)
    with row1_col1:
        with st.container(border=True):
            st.subheader(f"🔮 {ui['tool1_t']}")
            st.write(ui["tool1_d"])
            if st.button(ui["open_btn"], key="btn_predict", type="primary", use_container_width=True):
                st.switch_page("pages/1_Predict_Loss.py")

    with row1_col2:
        with st.container(border=True):
            st.subheader(f"🧪 {ui['tool2_t']}")
            st.write(ui["tool2_d"])
            if st.button(ui["open_btn"], key="btn_sim", use_container_width=True):
                st.switch_page("pages/2_What_If_Simulator.py")

    row2_col1, row2_col2 = st.columns(2)
    with row2_col1:
        with st.container(border=True):
            st.subheader(f"⚛️ {ui['tool3_t']}")
            st.write(ui["tool3_d"])
            if st.button(ui["open_btn"], key="btn_quantum", use_container_width=True):
                st.switch_page("pages/3_Quantum_vs_Classical_Lab.py")

    with row2_col2:
        with st.container(border=True):
            st.subheader(f"📊 {ui['tool4_t']}")
            st.write(ui["tool4_d"])
            if st.button(ui["open_btn"], key="btn_shap", use_container_width=True):
                st.switch_page("pages/4_SHAP_Insights.py")

    row3_col1, row3_col2 = st.columns([1, 1])
    with row3_col1:
        with st.container(border=True):
            st.subheader(f"📈 {ui['tool5_t']}")
            st.write(ui["tool5_d"])
            if st.button(ui["open_btn"], key="btn_stats", use_container_width=True):
                st.switch_page("pages/5_Market_Statistics.py")