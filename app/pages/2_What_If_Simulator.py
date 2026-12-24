import json
import os
import sys
import numpy as np
import pandas as pd
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.explainability.shap_explainer import explain_single_prediction, load_explainer
from src.i18n.ui_text import get_ui
from src.utils.crop_scoring import compute_adaptive_crop_score
from src.utils.session_defaults import init_shared_state
from src.utils.theme import apply_theme
from src.utils.voice_helper import render_page_voice_guide, text_to_speech_bytes

st.set_page_config(page_title="What-If Simulator | AgriWaste AI", page_icon="🧪", layout="wide")
apply_theme()
init_shared_state()

with open("src/i18n/translations.json", "r", encoding="utf-8") as f:
    TRANSLATIONS = json.load(f)

qp = st.query_params
if "lang" in qp and qp["lang"] in TRANSLATIONS:
    st.session_state["lang"] = qp["lang"]
elif "lang" not in st.session_state:
    st.session_state["lang"] = "en"

lang = st.session_state["lang"]
t = TRANSLATIONS[lang]
ui = get_ui(lang)

if st.button(ui["back_dash"]):
    st.session_state["started"] = True
    st.switch_page("main.py")

st.title(f"🧪 {ui['tool2_t']}")
st.write(ui["tool2_d"])

crop_type = st.session_state["crop_type"]
quantity_kg = st.session_state["quantity_kg"]

sim_voice = (
    f"{ui['tool2_t']}. {ui['tool2_d']} "
    f"{ui['selected_crop']}: {t['crops'][crop_type]}. "
    f"{ui['harvest_qty']}: {quantity_kg} kg. "
    f"{ui['cur_scenario']} vs {ui['sim_scenario']}. {ui['compare_btn']}."
)
render_page_voice_guide(sim_voice, lang, key_prefix="what_if")

st.markdown("---")

CROP_ICONS = {
    "Tomato": "🍅", "Onion": "🧅", "Potato": "🥔", "Banana": "🍌", "Mango": "🥭",
    "Grapes": "🍇", "Apple": "🍎", "Chilli": "🌶️", "Brinjal": "🍆", "Cabbage": "🥬",
    "Carrot": "🥕", "Rice": "🌾", "Wheat": "🌿", "Groundnut": "🥜", "Cotton": "☁️",
}
STORAGE_ICONS = {"Open": "☀️", "Ventilated": "🌬️", "Cold Storage": "❄️"}
PACK_ICONS = {"Sacks": "🛍️", "Bamboo Basket": "🧺", "Plastic Crate": "📦"}

storage_list = list(STORAGE_ICONS.keys())
pack_list = list(PACK_ICONS.keys())

st.info(
    f"**{ui['selected_crop']}:** {CROP_ICONS[crop_type]} {t['crops'][crop_type]} &nbsp;|&nbsp; "
    f"**{ui['harvest_qty']}:** {quantity_kg:,} kg  \n"
    f"*({ui['change_hint']})*"
)

col_cur, col_sim = st.columns(2)

with col_cur:
    st.subheader(f"📍 {ui['cur_scenario']}")
    cur_storage = st.selectbox(
        f"🏚️ {t['storage_type']}",
        storage_list,
        index=storage_list.index(st.session_state["storage_type"]),
        format_func=lambda x: f"{STORAGE_ICONS[x]} {t['storage'][x]}",
    )
    cur_pack = st.selectbox(
        f"📦 {t['packaging_type']}",
        pack_list,
        index=pack_list.index(st.session_state["packaging_type"]),
        format_func=lambda x: f"{PACK_ICONS[x]} {t['packaging'][x]}",
    )
    cur_temp = st.slider(f"🌡️ {t['temperature_c']} (Current)", 5.0, 45.0, float(st.session_state.get("live_temp", 28.0)), 0.5)
    cur_hum = st.slider(f"💧 {t['humidity_pct']} (Current)", 20.0, 95.0, float(st.session_state.get("live_hum", 65.0)), 1.0)
    cur_moist = st.slider(f"💦 {t['moisture_pct']} (Current)", 8.0, 28.0, 16.0, 0.5)
    cur_days = st.slider(f"📅 {t['storage_days']} (Current)", 1, 30, 7)
    cur_trans = st.slider(f"🚚 {t['transport_hours']} (Current)", 1.0, 48.0, 10.0, 0.5)

with col_sim:
    st.subheader(f"✨ {ui['sim_scenario']}")
    sim_storage = st.selectbox(
        f"🏚️ {t['storage_type']} (What-If)",
        storage_list,
        index=storage_list.index("Ventilated"),
        format_func=lambda x: f"{STORAGE_ICONS[x]} {t['storage'][x]}",
        key="sim_storage_type",
    )
    sim_pack = st.selectbox(
        f"📦 {t['packaging_type']} (What-If)",
        pack_list,
        index=pack_list.index("Plastic Crate"),
        format_func=lambda x: f"{PACK_ICONS[x]} {t['packaging'][x]}",
        key="sim_packaging_type",
    )
    sim_temp = st.slider(f"🌡️ {t['temperature_c']} (What-If)", 5.0, 45.0, 22.0, 0.5)
    sim_hum = st.slider(f"💧 {t['humidity_pct']} (What-If)", 20.0, 95.0, 62.0, 1.0)
    sim_moist = st.slider(f"💦 {t['moisture_pct']} (What-If)", 8.0, 28.0, 12.0, 0.5)
    sim_days = st.slider(f"📅 {t['storage_days']} (What-If)", 1, 30, 5)
    sim_trans = st.slider(f"🚚 {t['transport_hours']} (What-If)", 1.0, 48.0, 4.0, 0.5)

st.write("")
if st.button(f"🔄 {ui['compare_btn']}", type="primary", use_container_width=True):
    model, prep, explainer = load_explainer()
    encoders = prep["encoders"]
    scaler = prep["scaler"]
    feature_cols = prep["feature_cols"]

    def run_scenario(storage, pack, temp, hum, moist, days, trans):
        raw_input = {
            "crop_type": crop_type,
            "storage_type": storage,
            "packaging_type": pack,
            "temperature_c": temp,
            "humidity_pct": hum,
            "moisture_pct": moist,
            "storage_days": days,
            "transport_hours": trans,
            "quantity_kg": quantity_kg,
        }
        encoded = dict(raw_input)
        for col in ["crop_type", "storage_type", "packaging_type"]:
            encoded[col] = int(encoders[col].transform([encoded[col]])[0])
        df_in = pd.DataFrame([encoded])[feature_cols]
        X_scaled = scaler.transform(df_in)
        raw_ml = float(np.clip(model.predict(X_scaled)[0], 1.0, 65.0))
        factors = explain_single_prediction(X_scaled, explainer, feature_cols)
        return compute_adaptive_crop_score(raw_input, factors, ml_loss_pct=raw_ml)

    cur_res = run_scenario(cur_storage, cur_pack, cur_temp, cur_hum, cur_moist, cur_days, cur_trans)
    sim_res = run_scenario(sim_storage, sim_pack, sim_temp, sim_hum, sim_moist, sim_days, sim_trans)

    cur_loss_pct = cur_res["adaptive_loss_pct"]
    sim_loss_pct = sim_res["adaptive_loss_pct"]
    saved_pct = round(cur_loss_pct - sim_loss_pct, 1)
    saved_kg = round((saved_pct / 100.0) * quantity_kg, 1)

    st.markdown("---")
    r1, r2, r3 = st.columns(3)
    r1.metric(ui["cur_loss"], f"{cur_loss_pct:.1f}%", f"{round(cur_loss_pct * quantity_kg / 100, 1)} kg")
    r2.metric(ui["sim_loss"], f"{sim_loss_pct:.1f}%", delta=f"{sim_loss_pct - cur_loss_pct:+.1f}%")
    r3.metric(ui["crop_saved"], f"{saved_kg:+.1f} kg", delta=f"{saved_pct:+.1f}%")

    if saved_kg > 0:
        msg = f"Switching to the What-If scenario saves {saved_kg:.1f} kg of {t['crops'][crop_type]}."
        st.success(msg)
    elif saved_kg < 0:
        msg = f"The What-If scenario increases loss by {abs(saved_kg):.1f} kg for {t['crops'][crop_type]}."
        st.error(msg)
    else:
        msg = "Both scenarios result in the same projected spoilage."
        st.info(msg)

    audio_bytes = text_to_speech_bytes(
        f"{ui['cur_loss']}: {cur_loss_pct:.1f}%. {ui['sim_loss']}: {sim_loss_pct:.1f}%. {msg}",
        lang_code=lang,
    )
    if audio_bytes:
        st.markdown(f"### 🔊 {t['listen_btn']}")
        st.audio(audio_bytes, format="audio/mp3")

    if sim_res["warnings"]:
        st.markdown("#### ⚠️ What-If Scenario Warnings")
        for w in sim_res["warnings"]:
            st.warning(w)