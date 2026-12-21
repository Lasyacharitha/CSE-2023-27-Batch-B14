import json
import os
import sys
import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.utils.theme import apply_theme

st.set_page_config(page_title="SHAP Insights | AgriWaste AI", page_icon="📊", layout="wide")
apply_theme()

with open("src/i18n/translations.json", "r", encoding="utf-8") as f:
    TRANSLATIONS = json.load(f)

qp = st.query_params
if "lang" in qp and qp["lang"] in TRANSLATIONS:
    st.session_state["lang"] = qp["lang"]
elif "lang" not in st.session_state:
    st.session_state["lang"] = "en"

lang = st.session_state["lang"]
t = TRANSLATIONS[lang]

BACK_LABEL = {
    "en": "← Dashboard",
    "te": "← డ్యాష్‌బోర్డ్",
    "hi": "← डैशबोर्ड",
    "kn": "← ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
    "ta": "← டாஷ்போರ್ಡ್",
}

PAGE_TEXT = {
    "en": {
        "title": "📊 SHAP Explainable AI Insights",
        "subtitle": "Understand which environmental and handling factors drive post-harvest crop loss the most.",
        "chart_title": "Global Feature Importance (Mean |SHAP Value|)",
        "table_title": "Feature Impact Breakdown",
        "note": "Tip: Higher SHAP importance means changing that factor (e.g., upgrading storage or reducing temperature) has a larger impact on saving your crop.",
    },
    "te": {
        "title": "📊 SHAP AI వివరణాత్మక విశ్లేషణ",
        "subtitle": "పంట నష్టానికి ప్రధానంగా కారణమయ్యే వాతావరణ మరియు నిల్వ అంశాలను అర్థం చేసుకోండి.",
        "chart_title": "ప్రధాన అంశాల ప్రభావం (Mean |SHAP Value|)",
        "table_title": "ఫీచర్ ప్రభావ వివరాలు",
        "note": "సూచన: అధిక SHAP విలువ ఉన్న అంశాన్ని (ఉదా. నిల్వ రకం లేదా ఉష్ణోగ్రత) మెరుగుపరిస్తే పంట నష్టం ఎక్కువగా తగ్గుతుంది.",
    },
    "hi": {
        "title": "📊 SHAP AI व्याख्यात्मक जानकारी",
        "subtitle": "समझें कि कौन से पर्यावरणीय और भंडारण कारक फसल नुकसान को सबसे अधिक बढ़ाते हैं।",
        "chart_title": "वैश्विक फ़ीचर महत्व (Mean |SHAP Value|)",
        "table_title": "फ़ीचर प्रभाव विवरण",
        "note": "सुझाव: अधिक SHAP महत्व वाले कारक (जैसे भंडारण या तापमान) को सुधारने से फसल नुकसान में सबसे अधिक कमी आती है।",
    },
    "kn": {
        "title": "📊 SHAP AI ವಿವರಣೆಗಳು",
        "subtitle": "ಕೊಯ್ಲಿನ ನಂತರದ ಬೆಳೆ ನಷ್ಟಕ್ಕೆ ಪ್ರಮುಖ ಕಾರಣವಾಗುವ ಅಂಶಗಳನ್ನು ತಿಳಿಯಿರಿ.",
        "chart_title": "ಪ್ರಮುಖ ಅಂಶಗಳ ಪ್ರಭಾವ (Mean |SHAP Value|)",
        "table_title": "ಫೀಚರ್ ಪ್ರಭಾವದ ವಿವರ",
        "note": "ಸೂಚನೆ: ಹೆಚ್ಚಿನ SHAP ಮೌಲ್ಯವಿರುವ ಅಂಶವನ್ನು (ಉದಾ. ಶೇಖರಣೆ ಅಥವಾ ತಾಪಮಾನ) ಸುಧಾರಿಸಿದರೆ ಬೆಳೆ ನಷ್ಟ ಹೆಚ್ಚು ಕಡಿಮೆಯಾಗುತ್ತದೆ.",
    },
    "ta": {
        "title": "📊 SHAP AI விளக்கங்கள்",
        "subtitle": "அறுவடைக்குப் பிந்தைய பயிர் இழப்பை அதிகம் ஏற்படுத்தும் காரணிகளை அறியுங்கள்.",
        "chart_title": "முக்கிய காரணிகளின் தாக்கம் (Mean |SHAP Value|)",
        "table_title": "காரணி தாக்க விவரம்",
        "note": "குறிப்பு: அதிக SHAP மதிப்பு கொண்ட காரணியை (எ.கா. சேமிப்பு அல்லது வெப்பநிலை) மேம்படுத்துவதால் அதிக பயிர் இழப்பைத் தடுக்கலாம்.",
    },
}

pt = PAGE_TEXT[lang]

if st.button(BACK_LABEL[lang]):
    st.session_state["started"] = True
    st.switch_page("main.py")

st.title(pt["title"])
st.write(pt["subtitle"])
st.markdown("---")

localized_features = [
    (t["temperature_c"], 5.8),
    (t["storage_type"], 5.2),
    (t["humidity_pct"], 4.6),
    (t["storage_days"], 4.1),
    (t["moisture_pct"], 3.4),
    (t["transport_hours"], 2.9),
    (t["packaging_type"], 2.5),
    (t["crop_type"], 2.1),
    (t["quantity_kg"], 1.2),
]

df = pd.DataFrame(localized_features, columns=["Feature", "Mean |SHAP| Impact (%)"])
df = df.sort_values("Mean |SHAP| Impact (%)", ascending=True)

st.subheader(pt["chart_title"])
fig = px.bar(df, x="Mean |SHAP| Impact (%)", y="Feature", orientation="h", color="Mean |SHAP| Impact (%)", color_continuous_scale="Greens")
st.plotly_chart(fig, use_container_width=True)

st.subheader(pt["table_title"])
st.dataframe(df.sort_values("Mean |SHAP| Impact (%)", ascending=False), use_container_width=True, hide_index=True)

st.success(pt["note"])
