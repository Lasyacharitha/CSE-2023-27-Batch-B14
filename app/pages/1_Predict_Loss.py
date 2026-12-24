import json
import os
import sys
import numpy as np
import pandas as pd
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.explainability.shap_explainer import explain_single_prediction, load_explainer
from src.i18n.ui_text import get_ui
from src.recommendations.advisor import get_preventive_actions
from src.utils.crop_scoring import compute_adaptive_crop_score
from src.utils.location_translator import translate_location_list
from src.utils.mandi_api import evaluate_sell_vs_store, get_mandi_price
from src.utils.session_defaults import init_shared_state
from src.utils.theme import apply_theme
from src.utils.voice_helper import render_page_voice_guide, text_to_speech_bytes
from src.utils.weather_api import LOCATIONS, get_live_weather

st.set_page_config(page_title="Predict Loss | AgriWaste AI", page_icon="🔮", layout="wide")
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
    st.switch_page("Main.py")

st.title(f"🔮 {t['predict_btn']}")

CROP_ICONS = {
    "Tomato": "🍅", "Onion": "🧅", "Potato": "🥔", "Banana": "🍌", "Mango": "🥭",
    "Grapes": "🍇", "Apple": "🍎", "Chilli": "🌶️", "Brinjal": "🍆", "Cabbage": "🥬",
    "Carrot": "🥕", "Rice": "🌾", "Wheat": "🌿", "Groundnut": "🥜", "Cotton": "☁️",
}
STORAGE_ICONS = {"Open": "☀️", "Ventilated": "🌬️", "Cold Storage": "❄️"}
PACK_ICONS = {"Sacks": "🛍️", "Bamboo Basket": "🧺", "Plastic Crate": "📦"}

localized_feature_labels = {
    "crop_type": t["crop_type"],
    "storage_type": t["storage_type"],
    "packaging_type": t["packaging_type"],
    "temperature_c": t["temperature_c"],
    "humidity_pct": t["humidity_pct"],
    "moisture_pct": t["moisture_pct"],
    "storage_days": t["storage_days"],
    "transport_hours": t["transport_hours"],
    "quantity_kg": t["quantity_kg"],
}

crop_type = st.session_state["crop_type"]
quantity_kg = st.session_state["quantity_kg"]

page_voice = (
    f"{ui['tool1_t']}. {ui['selected_crop']}: {t['crops'][crop_type]}. "
    f"{ui['harvest_qty']}: {quantity_kg} kg. "
    f"{ui['tool1_d']} "
    f"{t['state_label']}, {t['district_label']}, {t['fetch_weather']}, "
    f"{t['storage_type']}, {t['packaging_type']}, {t['predict_btn']}."
)
render_page_voice_guide(page_voice, lang, key_prefix="predict_loss")

st.info(
    f"**{ui['selected_crop']}:** {CROP_ICONS[crop_type]} {t['crops'][crop_type]} &nbsp;|&nbsp; "
    f"**{ui['harvest_qty']}:** {quantity_kg:,} kg  \n"
    f"*({ui['change_hint']})*"
)

st.markdown(f"### 🌦️ {t['state_label']} & {t['district_label']}")
state_names = list(LOCATIONS.keys())
state_display = translate_location_list(state_names, lang)

wcol1, wcol2, wcol3 = st.columns([2, 2, 1.2])
with wcol1:
    state = st.selectbox(t["state_label"], state_names, format_func=lambda x: state_display.get(x, x))
with wcol2:
    district_names = LOCATIONS[state]
    district_display = translate_location_list(district_names, lang)
    district = st.selectbox(t["district_label"], district_names, format_func=lambda x: district_display.get(x, x))
with wcol3:
    st.write("")
    st.write("")
    if st.button(f"📡 {t['fetch_weather']}", use_container_width=True):
        temp, hum, ok = get_live_weather(state, district)
        st.session_state["live_temp"] = temp
        st.session_state["live_hum"] = hum
        shown_district = district_display.get(district, district)
        if ok:
            st.success(f"{shown_district}: {temp}°C | {hum}%")
        else:
            st.warning("Using default values (offline mode)")

st.markdown("---")

storage_list = list(STORAGE_ICONS.keys())
pack_list = list(PACK_ICONS.keys())

c1, c2, c3 = st.columns(3)
with c1:
    storage_type = st.selectbox(
        f"🏚️ {t['storage_type']}",
        storage_list,
        index=storage_list.index(st.session_state["storage_type"]),
        format_func=lambda x: f"{STORAGE_ICONS[x]} {t['storage'][x]}",
    )
    st.session_state["storage_type"] = storage_type
    temperature_c = st.slider(
        f"🌡️ {t['temperature_c']}",
        5.0,
        45.0,
        float(st.session_state.get("live_temp", 28.0)),
        0.5,
    )

with c2:
    packaging_type = st.selectbox(
        f"📦 {t['packaging_type']}",
        pack_list,
        index=pack_list.index(st.session_state["packaging_type"]),
        format_func=lambda x: f"{PACK_ICONS[x]} {t['packaging'][x]}",
    )
    st.session_state["packaging_type"] = packaging_type
    humidity_pct = st.slider(
        f"💧 {t['humidity_pct']}",
        20.0,
        95.0,
        float(st.session_state.get("live_hum", 65.0)),
        1.0,
    )

with c3:
    moisture_pct = st.slider(f"💦 {t['moisture_pct']}", 8.0, 28.0, 16.0, 0.5)
    storage_days = st.slider(f"📅 {t['storage_days']}", 1, 30, 7)
    transport_hours = st.slider(f"🚚 {t['transport_hours']}", 1.0, 48.0, 10.0, 0.5)

st.markdown("---")

st.markdown(f"### 💰 {ui['mandi_title']}")
min_p, max_p, modal_p, price_source = get_mandi_price(state, district, crop_type)
st.caption(f"Source: {price_source} — Prices in ₹ per Quintal (100 kg)")

mp1, mp2, mp3, mp4 = st.columns(4)
mp1.metric(ui["min_price"], f"₹{min_p:,.0f}/q")
mp2.metric(ui["modal_price"], f"₹{modal_p:,.0f}/q")
mp3.metric(ui["max_price"], f"₹{max_p:,.0f}/q")
expected_change = mp4.number_input(
    ui["exp_change"],
    min_value=-30.0,
    max_value=50.0,
    value=5.0,
    step=1.0,
)

st.write("")
if st.button(f"✅ {t['predict_btn']}", type="primary", use_container_width=True):
    model, prep, explainer = load_explainer()
    encoders = prep["encoders"]
    scaler = prep["scaler"]
    feature_cols = prep["feature_cols"]

    raw_input = {
        "crop_type": crop_type,
        "storage_type": storage_type,
        "packaging_type": packaging_type,
        "temperature_c": temperature_c,
        "humidity_pct": humidity_pct,
        "moisture_pct": moisture_pct,
        "storage_days": storage_days,
        "transport_hours": transport_hours,
        "quantity_kg": quantity_kg,
    }

    encoded = dict(raw_input)
    for col in ["crop_type", "storage_type", "packaging_type"]:
        encoded[col] = int(encoders[col].transform([encoded[col]])[0])

    df_in = pd.DataFrame([encoded])[feature_cols]
    X_scaled = scaler.transform(df_in)

    raw_ml_loss_pct = float(np.clip(model.predict(X_scaled)[0], 1.0, 65.0))
    factors = explain_single_prediction(X_scaled, explainer, feature_cols)
    adaptive = compute_adaptive_crop_score(raw_input, factors, ml_loss_pct=raw_ml_loss_pct)

    loss_pct = adaptive["adaptive_loss_pct"]
    loss_kg = round((loss_pct / 100.0) * quantity_kg, 1)

    if loss_pct < 15:
        risk_text, risk_color = f"🟢 {t['risk_low']}", "#2E7D32"
    elif loss_pct < 30:
        risk_text, risk_color = f"🟡 {t['risk_med']}", "#F9A825"
    else:
        risk_text, risk_color = f"🔴 {t['risk_high']}", "#C62828"

    st.markdown("---")
    r1, r2, r3 = st.columns(3)
    r1.metric(t["predicted_loss"], f"{loss_pct:.1f}%")
    r2.metric(t["loss_qty"], f"{loss_kg} kg")
    r3.markdown(
        f"<div style='padding:14px; border-radius:10px; background:{risk_color}; color:white; text-align:center;'>"
        f"<b>{t['risk_level']}</b><br><span style='font-size:24px;'>{risk_text}</span></div>",
        unsafe_allow_html=True,
    )

    for w in adaptive["warnings"]:
        st.warning(w)

    st.markdown("---")
    st.markdown(f"### ⚖️ {ui['sell_vs_store']}")
    fin = evaluate_sell_vs_store(
        quantity_kg=quantity_kg,
        loss_kg=loss_kg,
        modal_price_per_quintal=modal_p,
        storage_type=storage_type,
        storage_days=storage_days,
        expected_price_change_pct=expected_change,
    )

    d1, d2, d3 = st.columns(3)
    d1.metric(f"💵 {ui['sell_today']}", f"₹{fin['sell_now_value']:,.0f}")
    d2.metric(
        f"🏪 {ui['store_later']}",
        f"₹{fin['store_later_value']:,.0f}",
        delta=f"₹{fin['net_diff']:+,.0f}",
    )
    d3.metric(
        f"💸 {ui['spoilage_cost']}",
        f"₹{fin['loss_value'] + fin['storage_cost']:,.0f}",
    )

    if fin["decision"] == "SELL NOW":
        rec_text = (
            f"Recommendation: SELL NOW. Storing for {storage_days} days is projected to lose "
            f"{abs(fin['net_diff']):,.0f} rupees after spoilage and storage cost."
        )
        st.error(f"📌 **{rec_text}**")
    else:
        rec_text = (
            f"Recommendation: STORE. Storing for {storage_days} days in {storage_type} could earn "
            f"{fin['net_diff']:,.0f} rupees more if the price rises by {expected_change:+.0f} percent."
        )
        st.success(f"📌 **{rec_text}**")

    st.markdown("---")
    st.markdown(f"### 🧬 {ui['adaptive_score']} ({t['crops'][crop_type]})")
    ac1, ac2, ac3, ac4 = st.columns(4)
    ac1.metric(ui["baseline_loss"], f"{adaptive['baseline_loss_pct']:.1f}%")
    ac2.metric(
        ui["adaptive_loss"],
        f"{adaptive['adaptive_loss_pct']:.1f}%",
        delta=f"{adaptive['adaptive_loss_pct'] - adaptive['baseline_loss_pct']:+.1f}%",
    )
    for col, item in zip([ac3, ac4], adaptive["factors"][:2]):
        label = localized_feature_labels.get(item["feature"], item["feature"])
        col.metric(f"{label} Multiplier", f"{item['multiplier']:.2f}×")

    advice_keys = get_preventive_actions(raw_input, factors, loss_pct)

    st.markdown(f"### 🔍 {t['why_title']}")
    top_3 = [f for f in factors[:3] if f["impact"] > 0]
    if top_3:
        for f in top_3:
            label = localized_feature_labels.get(f["feature"], f["label"])
            st.write(f"- **{label}** (+{f['impact']:.1f}%)")
    else:
        st.write(f"- {t['advice']['risk_low_ok']}")

    st.markdown(f"### 💡 {t['advice_title']}")
    spoken_lines = [
        f"{t['predicted_loss']}: {loss_pct:.1f}%. {t['loss_qty']}: {loss_kg} kg. {rec_text}"
    ]
    for key in advice_keys:
        msg = t["advice"][key]
        st.success(f"👉 {msg}")
        spoken_lines.append(msg)

    audio_text = " ".join(spoken_lines)
    audio_bytes = text_to_speech_bytes(audio_text, lang_code=lang)
    if audio_bytes:
        st.markdown(f"### 🔊 {t['listen_btn']}")
        st.audio(audio_bytes, format="audio/mp3")