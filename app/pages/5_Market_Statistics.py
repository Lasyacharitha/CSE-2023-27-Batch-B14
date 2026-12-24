import json
import os
import sys
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.i18n.ui_text import get_ui
from src.utils.crop_statistics import get_crop_3yr_statistics
from src.utils.session_defaults import init_shared_state
from src.utils.theme import apply_theme
from src.utils.voice_helper import render_page_voice_guide

st.set_page_config(page_title="Market Statistics | AgriWaste AI", page_icon="📈", layout="wide")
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

crop_type = st.session_state["crop_type"]
quantity_kg = st.session_state["quantity_kg"]
crop_display = t["crops"].get(crop_type, crop_type)

df = get_crop_3yr_statistics(crop_type, quantity_kg)
row_2023 = df[df["Year"] == "2023"].iloc[0]
row_2026 = df[df["Year"] == "2026"].iloc[0]
row_2029 = df[df["Year"] == "2029"].iloc[0]

st.title(f"📈 3-Year Market, Loss & Profit Statistics — {crop_display}")

stats_voice = (
    f"3-Year Market, Loss and Profit Statistics for {crop_display}. "
    f"Harvested quantity: {quantity_kg} kg. "
    f"In 2023, the price was {row_2023['Modal Price (₹/q)']:,.0f} rupees per quintal. "
    f"In 2026, the price is {row_2026['Modal Price (₹/q)']:,.0f} rupees per quintal. "
    f"In 2029, the forecasted price is {row_2029['Modal Price (₹/q)']:,.0f} rupees per quintal, "
    f"with a projected net profit of {row_2029['Net Profit / Loss (₹)']:,.0f} rupees."
)
render_page_voice_guide(stats_voice, lang, key_prefix="market_stats")

st.info(
    f"**{ui['selected_crop']}:** {crop_display} &nbsp;|&nbsp; "
    f"**{ui['harvest_qty']}:** {quantity_kg:,} kg  \n"
    f"*({ui['change_hint']})*"
)

m1, m2, m3, m4 = st.columns(4)
m1.metric("2023 Price (3 Yrs Ago)", f"₹{row_2023['Modal Price (₹/q)']:,.0f}/q")
m2.metric(
    "2026 Price (Current)",
    f"₹{row_2026['Modal Price (₹/q)']:,.0f}/q",
    delta=f"₹{row_2026['Modal Price (₹/q)'] - row_2023['Modal Price (₹/q)']:+,.0f}",
)
m3.metric(
    "2029 Price (3 Yrs Forecast)",
    f"₹{row_2029['Modal Price (₹/q)']:,.0f}/q",
    delta=f"₹{row_2029['Modal Price (₹/q)'] - row_2026['Modal Price (₹/q)']:+,.0f}",
)
m4.metric(
    "2029 Projected Net Profit",
    f"₹{row_2029['Net Profit / Loss (₹)']:,.0f}",
    delta=f"₹{row_2029['Net Profit / Loss (₹)'] - row_2026['Net Profit / Loss (₹)']:+,.0f}",
)

st.markdown("---")

c1, c2 = st.columns(2)
with c1:
    st.subheader("💰 Market Price Trend (2023–2029)")
    fig_price = px.line(
        df,
        x="Year",
        y="Modal Price (₹/q)",
        color="Period",
        markers=True,
        color_discrete_map={
            "Past (Historical)": "#5C6BC0",
            "Current": "#2E7D32",
            "Projected (Forecast)": "#F9A825",
        },
    )
    st.plotly_chart(fig_price, use_container_width=True)

with c2:
    st.subheader("🌾 Harvested Quantity vs. Post-Harvest Loss")
    fig_qty = go.Figure()
    fig_qty.add_trace(
        go.Bar(x=df["Year"], y=df["Harvested Qty (kg)"], name="Harvested Qty (kg)", marker_color="#66BB6A")
    )
    fig_qty.add_trace(
        go.Scatter(
            x=df["Year"],
            y=df["Post-Harvest Loss (%)"],
            name="Loss (%)",
            yaxis="y2",
            mode="lines+markers",
            line=dict(color="#C62828", width=3),
        )
    )
    fig_qty.update_layout(
        yaxis=dict(title="Quantity (kg)"),
        yaxis2=dict(title="Loss (%)", overlaying="y", side="right"),
        legend=dict(orientation="h", y=-0.2),
    )
    st.plotly_chart(fig_qty, use_container_width=True)

st.subheader("📊 Net Profit / Loss vs. Cultivation Cost & Loss Value (₹)")
fig_fin = px.bar(
    df,
    x="Year",
    y=["Cultivation Cost (₹)", "Loss Value (₹)", "Net Profit / Loss (₹)"],
    barmode="group",
    color_discrete_map={
        "Cultivation Cost (₹)": "#78909C",
        "Loss Value (₹)": "#EF5350",
        "Net Profit / Loss (₹)": "#2E7D32",
    },
)
st.plotly_chart(fig_fin, use_container_width=True)

st.subheader("📋 7-Year Crop Statistics Table")
st.dataframe(df, use_container_width=True, hide_index=True)
st.caption("Note: 2023–2025 values are trend-based historical estimates, 2026 is current baseline, and 2027–2029 are projected forecasts based on annual market price trends and storage-loss improvements.")