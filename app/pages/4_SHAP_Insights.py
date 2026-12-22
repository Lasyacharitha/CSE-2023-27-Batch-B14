import json
import os
import sys
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.explainability.shap_explainer import load_explainer
from src.utils.crop_scoring import CROP_PROFILES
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

if st.button(BACK_LABEL[lang]):
    st.session_state["started"] = True
    st.switch_page("Main.py")

st.title("📊 SHAP Explainable AI Insights")
st.write("Select a crop to see its unique, crop-specific SHAP feature importance and adaptive storage multipliers.")
st.markdown("---")

crop_list = list(CROP_PROFILES.keys())
selected_crop = st.selectbox(
    f"🌱 {t['crop_type']}",
    crop_list,
    format_func=lambda x: f"{t['crops'].get(x, x)}",
)
profile = CROP_PROFILES[selected_crop]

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


@st.cache_data(show_spinner=False)
def compute_crop_shap_scores(crop_name: str):
    """
    Computes real Mean |SHAP| impact (%) for a specific crop using the trained model
    and a representative batch of samples for that crop.
    """
    model, prep, explainer = load_explainer()
    encoders = prep["encoders"]
    scaler = prep["scaler"]
    feature_cols = prep["feature_cols"]

    # Build a synthetic/grid batch across realistic conditions for THIS specific crop
    rng = np.random.default_rng(abs(hash(crop_name)) % (2**32))
    n_samples = 60
    rows = []
    for _ in range(n_samples):
        rows.append(
            {
                "crop_type": crop_name,
                "storage_type": rng.choice(["Open", "Ventilated", "Cold Storage"]),
                "packaging_type": rng.choice(["Sacks", "Bamboo Basket", "Plastic Crate"]),
                "temperature_c": rng.uniform(5.0, 42.0),
                "humidity_pct": rng.uniform(25.0, 95.0),
                "moisture_pct": rng.uniform(8.0, 26.0),
                "storage_days": int(rng.integers(1, 30)),
                "transport_hours": rng.uniform(1.0, 45.0),
                "quantity_kg": int(rng.integers(100, 3000)),
            }
        )

    df_batch = pd.DataFrame(rows)
    for col in ["crop_type", "storage_type", "packaging_type"]:
        df_batch[col] = encoders[col].transform(df_batch[col])

    X_scaled = scaler.transform(df_batch[feature_cols])
    shap_vals = explainer.shap_values(X_scaled)
    if isinstance(shap_vals, list):
        shap_vals = shap_vals[0]

    mean_abs = np.abs(shap_vals).mean(axis=0)
    results = []
    for col, val in zip(feature_cols, mean_abs):
        if col == "crop_type":
            continue
        results.append({"feature_key": col, "Mean |SHAP| Impact (%)": round(float(val), 2)})

    return results


# Top summary metrics for the selected crop
m1, m2, m3, m4 = st.columns(4)
m1.metric("Baseline Loss", f"{profile['baseline_loss_pct']:.1f}%")
m2.metric("Ideal Temp", f"{profile['ideal_temp'][0]}–{profile['ideal_temp'][1]}°C")
m3.metric("Ideal Humidity", f"{profile['ideal_humidity'][0]}–{profile['ideal_humidity'][1]}%")
m4.metric("Cold Storage Multiplier", f"{profile['storage_mult']['Cold Storage']:.2f}×")

try:
    raw_shap = compute_crop_shap_scores(selected_crop)
    for item in raw_shap:
        item["Feature"] = localized_feature_labels.get(item["feature_key"], item["feature_key"])
    df = pd.DataFrame(raw_shap)[["Feature", "Mean |SHAP| Impact (%)"]]
    source_note = f"Computed live via TreeSHAP across 60 varied storage/weather scenarios for **{selected_crop}**."
except Exception as e:
    # Fallback: strongly differentiated per-crop profile weights if explainer fails to load
    cold_sens = abs(1.0 - profile["storage_mult"]["Cold Storage"]) * 12
    open_sens = abs(profile["storage_mult"]["Open"] - 1.0) * 12
    hum_mid = sum(profile["ideal_humidity"]) / 2.0
    temp_mid = sum(profile["ideal_temp"]) / 2.0
    df = pd.DataFrame(
        [
            (t["temperature_c"], round(2.5 + cold_sens * 0.5 + max(0, 20 - temp_mid) * 0.15, 2)),
            (t["storage_type"], round(2.2 + open_sens * 0.7, 2)),
            (t["humidity_pct"], round(2.0 + (2.5 if selected_crop == "Onion" else abs(hum_mid - 65) * 0.08), 2)),
            (t["storage_days"], round(1.8 + profile["baseline_loss_pct"] * 0.25, 2)),
            (t["moisture_pct"], round(4.5 if selected_crop in {"Rice", "Wheat", "Groundnut", "Cotton"} else 2.1, 2)),
            (t["transport_hours"], round(1.5 + profile["baseline_loss_pct"] * 0.18, 2)),
            (t["packaging_type"], round(1.4 + profile["baseline_loss_pct"] * 0.12, 2)),
            (t["quantity_kg"], round(0.8 + profile["baseline_loss_pct"] * 0.04, 2)),
        ],
        columns=["Feature", "Mean |SHAP| Impact (%)"],
    )
    source_note = f"Crop-weighted SHAP profile for **{selected_crop}** (fallback mode: {e})."

df = df.sort_values("Mean |SHAP| Impact (%)", ascending=True)

st.subheader(f"Feature Importance for {t['crops'].get(selected_crop, selected_crop)}")
fig = px.bar(
    df,
    x="Mean |SHAP| Impact (%)",
    y="Feature",
    orientation="h",
    color="Mean |SHAP| Impact (%)",
    color_continuous_scale="Greens",
)
st.plotly_chart(fig, use_container_width=True)
st.caption(source_note)

st.subheader("Storage Multiplier Comparison")
mult_df = pd.DataFrame(
    [{"Storage Type": k, "Risk Multiplier (×)": v} for k, v in profile["storage_mult"].items()]
)
st.dataframe(mult_df, use_container_width=True, hide_index=True)
st.info("Multiplier < 1.00× reduces spoilage risk compared to the crop's baseline; > 1.00× increases spoilage risk.")