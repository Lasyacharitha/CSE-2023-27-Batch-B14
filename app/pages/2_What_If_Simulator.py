import json
import joblib
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="What-If Simulator | AgriWaste AI", page_icon="🎛️", layout="wide")
from src.utils.theme import apply_theme
apply_theme()

# Hide default sidebar
st.markdown(
    """
    <style>
        [data-testid="stSidebar"] {display: none !important;}
        [data-testid="collapsedControl"] {display: none !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

with open("src/i18n/translations.json", "r", encoding="utf-8") as f:
    TRANSLATIONS = json.load(f)

if "lang" not in st.session_state:
    st.session_state["lang"] = "en"

lang = st.session_state["lang"]
t = TRANSLATIONS[lang]

HOME_LABEL = {
    "en": "🏠 Home / Language",
    "te": "🏠 హోమ్ / భాష",
    "hi": "🏠 होम / भाषा",
    "kn": "🏠 ಹೋಮ್ / ಭಾಷೆ",
    "ta": "🏠 முகப்பு / மொழி",
}

st.markdown(
    f"""
    <a href="/?view=dashboard&lang={lang}" target="_self" style="text-decoration:none;">
        <button style="
            padding: 8px 16px;
            border-radius: 999px;
            border: 1px solid #D3E2D5;
            background-color: white;
            color: #1B3B1E;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            margin-bottom: 10px;
        ">← Dashboard</button>
    </a>
    """,
    unsafe_allow_html=True,
)

PAGE_TEXT = {
    "en": {
        "title": "🎛️ What-If Loss Reduction Simulator",
        "caption": "Compare your current plan against an improved storage/transport scenario.",
        "current": "📍 Current Plan",
        "improved": "✨ Improved Plan",
        "curr_loss": "Current Expected Loss",
        "imp_loss": "Improved Expected Loss",
        "saved": "Crop Saved",
    },
    "te": {
        "title": "🎛️ వాట్-ఇఫ్ నష్టం తగ్గింపు సిమ్యులేటర్",
        "caption": "మీ ప్రస్తుత నిల్వ/రవాణా పద్ధతిని మెరుగైన పద్ధతితో పోల్చండి.",
        "current": "📍 ప్రస్తుత పద్ధతి",
        "improved": "✨ మెరుగైన పద్ధతి",
        "curr_loss": "ప్రస్తుత అంచనా నష్టం",
        "imp_loss": "మెరుగైన అంచనా నష్టం",
        "saved": "ఆదా అయిన పంట",
    },
    "hi": {
        "title": "🎛️ व्हाट-इफ नुकसान कमी सिम्युलेटर",
        "caption": "अपनी वर्तमान योजना की तुलना बेहतर भंडारण/परिवहन योजना से करें।",
        "current": "📍 वर्तमान योजना",
        "improved": "✨ बेहतर योजना",
        "curr_loss": "वर्तमान अनुमानित नुकसान",
        "imp_loss": "बेहतर अनुमानित नुकसान",
        "saved": "बचाई गई फसल",
    },
    "kn": {
        "title": "🎛️ ವಾಟ್-ಇಫ್ ನಷ್ಟ ಕಡಿತ ಸಿಮ್ಯುಲೇಟರ್",
        "caption": "ನಿಮ್ಮ ಪ್ರಸ್ತುತ ಯೋಜನೆಯನ್ನು ಸುಧಾರಿತ ಶೇಖರಣೆ/ಸಾರಿಗೆಯೊಂದಿಗೆ ಹೋಲಿಸಿ.",
        "current": "📍 ಪ್ರಸ್ತುತ ಯೋಜನೆ",
        "improved": "✨ ಸುಧಾರಿತ ಯೋಜನೆ",
        "curr_loss": "ಪ್ರಸ್ತುತ ಅಂದಾಜು ನಷ್ಟ",
        "imp_loss": "ಸುಧಾರಿತ ಅಂದಾಜು ನಷ್ಟ",
        "saved": "ಉಳಿಸಿದ ಬೆಳೆ",
    },
    "ta": {
        "title": "🎛️ வாட்-இஃப் இழப்பு குறைப்பு சிமுலேட்டர்",
        "caption": "உங்கள் தற்போதைய திட்டத்தை மேம்படுத்தப்பட்ட சேமிப்பு/போக்குவரத்துடன் ஒப்பிடவும்.",
        "current": "📍 தற்போதைய திட்டம்",
        "improved": "✨ மேம்படுத்தப்பட்ட திட்டம்",
        "curr_loss": "தற்போதைய எதிர்பார்க்கப்படும் இழப்பு",
        "imp_loss": "மேம்படுத்தப்பட்ட இழப்பு",
        "saved": "சேமிக்கப்பட்ட பயிர்",
    },
}
pt = PAGE_TEXT[lang]

CROP_ICONS = {
    "Tomato": "🍅",
    "Onion": "🧅",
    "Potato": "🥔",
    "Banana": "🍌",
    "Mango": "🥭",
    "Grapes": "🍇",
    "Apple": "🍎",
    "Chilli": "🌶️",
    "Brinjal": "🍆",
    "Cabbage": "🥬",
    "Carrot": "🥕",
    "Rice": "🌾",
    "Wheat": "🌿",
    "Groundnut": "🥜",
    "Cotton": "☁️",
}

st.title(pt["title"])
st.caption(pt["caption"])

model = joblib.load("models/classical/xgb_regressor.pkl")
prep = joblib.load("data/processed/preprocessors.pkl")
encoders = prep["encoders"]
scaler = prep["scaler"]
feature_cols = prep["feature_cols"]


def predict_loss(crop, storage, pack, temp, hum, moist, days, trans, qty):
    row = {
        "crop_type": int(encoders["crop_type"].transform([crop])[0]),
        "storage_type": int(encoders["storage_type"].transform([storage])[0]),
        "packaging_type": int(encoders["packaging_type"].transform([pack])[0]),
        "temperature_c": temp,
        "humidity_pct": hum,
        "moisture_pct": moist,
        "storage_days": days,
        "transport_hours": trans,
        "quantity_kg": qty,
    }
    X = scaler.transform(pd.DataFrame([row])[feature_cols])
    return float(np.clip(model.predict(X)[0], 1.0, 65.0))


crop = st.selectbox(
    f"🌱 {t['crop_type']}",
    list(CROP_ICONS.keys()),
    format_func=lambda x: f"{CROP_ICONS[x]} {t['crops'][x]}",
)
qty = st.number_input(t["quantity_kg"], 50, 5000, 500, 50)

c1, c2 = st.columns(2)
with c1:
    st.subheader(pt["current"])
    s1 = st.selectbox(
        t["storage_type"],
        ["Open", "Ventilated", "Cold Storage"],
        index=0,
        format_func=lambda x: t["storage"][x],
        key="s1",
    )
    p1 = st.selectbox(
        t["packaging_type"],
        ["Sacks", "Bamboo Basket", "Plastic Crate"],
        index=0,
        format_func=lambda x: t["packaging"][x],
        key="p1",
    )
    t1 = st.slider(t["temperature_c"], 5.0, 45.0, 32.0, key="t1")
    h1 = st.slider(t["humidity_pct"], 20.0, 95.0, 75.0, key="h1")
    d1 = st.slider(t["storage_days"], 1, 30, 12, key="d1")
    tr1 = st.slider(t["transport_hours"], 1.0, 48.0, 18.0, key="tr1")

with c2:
    st.subheader(pt["improved"])
    s2 = st.selectbox(
        t["storage_type"],
        ["Open", "Ventilated", "Cold Storage"],
        index=2,
        format_func=lambda x: t["storage"][x],
        key="s2",
    )
    p2 = st.selectbox(
        t["packaging_type"],
        ["Sacks", "Bamboo Basket", "Plastic Crate"],
        index=2,
        format_func=lambda x: t["packaging"][x],
        key="p2",
    )
    t2 = st.slider(t["temperature_c"], 5.0, 45.0, 14.0, key="t2")
    h2 = st.slider(t["humidity_pct"], 20.0, 95.0, 60.0, key="h2")
    d2 = st.slider(t["storage_days"], 1, 30, 5, key="d2")
    tr2 = st.slider(t["transport_hours"], 1.0, 48.0, 6.0, key="tr2")

loss1 = predict_loss(crop, s1, p1, t1, h1, 16.0, d1, tr1, qty)
loss2 = predict_loss(crop, s2, p2, t2, h2, 16.0, d2, tr2, qty)
saved_kg = round(((loss1 - loss2) / 100.0) * qty, 1)

st.markdown("---")
m1, m2, m3 = st.columns(3)
m1.metric(pt["curr_loss"], f"{loss1:.1f}%")
m2.metric(pt["imp_loss"], f"{loss2:.1f}%", delta=f"{loss2 - loss1:.1f}%", delta_color="inverse")
m3.metric(pt["saved"], f"{saved_kg} kg")

fig = go.Figure(data=[
    go.Bar(name=pt["current"], x=[t["predicted_loss"]], y=[loss1], marker_color="#C62828"),
    go.Bar(name=pt["improved"], x=[t["predicted_loss"]], y=[loss2], marker_color="#2E7D32"),
])
fig.update_layout(barmode="group", yaxis_title="%", height=360)
st.plotly_chart(fig, use_container_width=True)