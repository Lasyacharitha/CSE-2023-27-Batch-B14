# Step 6: SHAP feature attribution & plain-language risk factors
import joblib
import numpy as np
import shap

FEATURE_LABELS = {
    "crop_type": "Crop Type",
    "storage_type": "Storage Method",
    "packaging_type": "Packaging",
    "temperature_c": "Temperature (°C)",
    "humidity_pct": "Humidity (%)",
    "moisture_pct": "Moisture (%)",
    "storage_days": "Storage Duration (Days)",
    "transport_hours": "Transport Time (Hours)",
    "quantity_kg": "Harvest Quantity (kg)",
}


def load_explainer():
    model = joblib.load("models/classical/xgb_regressor.pkl")
    prep = joblib.load("data/processed/preprocessors.pkl")
    explainer = shap.TreeExplainer(model)
    return model, prep, explainer


def explain_single_prediction(X_scaled: np.ndarray, explainer, feature_cols: list):
    """Returns sorted list of (feature_key, label, shap_impact) for a single sample."""
    shap_values = explainer.shap_values(X_scaled)[0]
    items = []
    for col, val in zip(feature_cols, shap_values):
        items.append({
            "feature": col,
            "label": FEATURE_LABELS.get(col, col),
            "impact": round(float(val), 2),
        })
    # Sort by largest positive contribution to crop loss first
    items.sort(key=lambda x: x["impact"], reverse=True)
    return items