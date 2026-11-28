from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]

CROP_FILE = ROOT / "data/processed/crop_loss_cleaned.csv"
MODEL_FILE = ROOT / "models/environment_model.joblib"

st.set_page_config(
    page_title="AgriWaste AI",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 AgriWaste AI")
st.subheader("AI-Based Prediction of Post-Harvest Crop Loss")

st.write(
    "An agricultural decision-support prototype combining "
    "historical crop-loss data, environmental assessment "
    "and market-based selling decisions."
)

crop_df = pd.read_csv(CROP_FILE)

tab1, tab2, tab3 = st.tabs([
    "Crop Loss Analysis",
    "Environmental Assessment",
    "Sell or Store Decision"
])

# --------------------------------------------------
# TAB 1: HISTORICAL CROP LOSS
# --------------------------------------------------

with tab1:
    st.header("Historical Crop Loss Analysis")

    crop_names = sorted(crop_df["crop"].unique())

    selected_crop = st.selectbox(
        "Select crop",
        crop_names
    )

    crop = crop_df[crop_df["crop"] == selected_crop].iloc[0]

    col1, col2 = st.columns(2)

    col1.metric(
        "Farm-level loss",
        f"{crop['farm_loss_percent']:.2f}%"
    )

    col2.metric(
        "Market-level loss",
        f"{crop['market_loss_percent']:.2f}%"
    )

    st.info(
        "These are historical crop-level reference values, "
        "not predictions for an individual farmer's produce."
    )

    st.subheader("Crop-wise historical loss")

    st.dataframe(
        crop_df.sort_values(
            "farm_loss_percent",
            ascending=False
        ),
        use_container_width=True
    )

# --------------------------------------------------
# TAB 2: ENVIRONMENTAL ASSESSMENT
# --------------------------------------------------

with tab2:
    st.header("Storage Environmental Assessment")

    st.write(
        "Enter environmental measurements to classify "
        "the conditions as GOOD or BAD."
    )

    with st.form("environment_form"):
        col1, col2 = st.columns(2)

        with col1:
            temperature = st.number_input(
                "Temperature",
                value=25.0
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=60.0
            )

        with col2:
            light = st.number_input(
                "Light intensity",
                min_value=0.0,
                value=50.0
            )

            co2 = st.number_input(
                "CO2 level",
                min_value=0.0,
                value=400.0
            )

        submitted = st.form_submit_button(
            "Assess Environment"
        )

    if submitted:
        if MODEL_FILE.exists():
            saved = joblib.load(MODEL_FILE)
            model = saved["model"]
            features = saved["features"]

            input_data = pd.DataFrame(
                [[temperature, humidity, light, co2]],
                columns=features
            )

            prediction = model.predict(input_data)[0]

            if prediction == 1:
                st.success(
                    "GOOD: The model classifies these "
                    "environmental conditions as suitable."
                )
            else:
                st.warning(
                    "BAD: The model classifies these "
                    "environmental conditions as suboptimal."
                )

            st.caption(
                "This classification does not directly predict "
                "crop weight loss, spoilage or shelf life. "
                "Model generalization across fruit types is limited."
            )
        else:
            st.error("Trained model file was not found.")

# --------------------------------------------------
# TAB 3: SELL OR STORE DECISION
# --------------------------------------------------

with tab3:
    st.header("Market-Based Sell or Store Decision")

    st.write(
        "Compare estimated net returns from selling now "
        "against storing and selling later."
    )

    st.caption(
        "All values are user-provided assumptions. "
        "This is a decision calculator, not a future-price forecast."
    )

    with st.form("decision_form"):
        quantity = st.number_input(
            "Available quantity (kg)",
            min_value=1.0,
            value=100.0
        )

        current_price = st.number_input(
            "Current mandi price (₹/kg)",
            min_value=0.0,
            value=20.0
        )

        minimum_price = st.number_input(
            "Minimum acceptable selling price (₹/kg)",
            min_value=0.0,
            value=25.0
        )

        future_price = st.number_input(
            "Expected future selling price (₹/kg)",
            min_value=0.0,
            value=30.0
        )

        storage_loss = st.number_input(
            "Estimated storage loss (%)",
            min_value=0.0,
            max_value=100.0,
            value=5.0
        )

        transport_loss = st.number_input(
            "Estimated transportation loss (%)",
            min_value=0.0,
            max_value=100.0,
            value=2.0
        )

        storage_cost = st.number_input(
            "Storage cost (₹ per initial kg)",
            min_value=0.0,
            value=1.0
        )

        transport_cost = st.number_input(
            "Transportation cost (₹ per initial kg)",
            min_value=0.0,
            value=1.0
        )

        calculate = st.form_submit_button(
            "Compare Decisions"
        )

    if calculate:
        sell_now_quantity = quantity * (
            1 - transport_loss / 100
        )

        sell_now_net = (
            sell_now_quantity * current_price
            - quantity * transport_cost
        )

        if current_price >= minimum_price:
            st.success(
                "Current price meets your minimum acceptable price. "
                "Selling now is the preferred option under this rule."
            )

        store_quantity = (
            quantity
            * (1 - storage_loss / 100)
            * (1 - transport_loss / 100)
        )

        store_net = (
            store_quantity * future_price
            - quantity * (storage_cost + transport_cost)
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Estimated net return: Sell now",
            f"₹{sell_now_net:,.2f}"
        )

        col2.metric(
            "Estimated net return: Store and sell",
            f"₹{store_net:,.2f}"
        )

        if current_price >= minimum_price:
            st.info(
                "The minimum-price rule recommends selling now. "
                "Compare the estimated returns as additional information."
            )
        elif store_net > sell_now_net:
            st.success(
                "Store and sell later has the higher estimated "
                "net return under the entered assumptions."
            )
        else:
            st.success(
                "Selling now has the higher estimated "
                "net return under the entered assumptions."
            )

        st.caption(
            "The calculation assumes storage and transport losses "
            "are sequential percentages. It excludes unentered costs, "
            "price uncertainty and crop-specific shelf-life constraints. "
            "Check storage feasibility before relying on a storage option."
        )

st.divider()

st.caption(
    "AgriWaste AI | Academic project prototype | "
    "Historical data and model outputs are subject to dataset limitations."
)
