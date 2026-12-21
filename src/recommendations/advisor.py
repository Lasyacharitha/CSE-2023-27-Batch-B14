# Step 7: Preventive recommendations & what-if simulator
def get_preventive_actions(input_data: dict, top_factors: list, loss_pct: float):
    """
    Generates clear, practical preventive advice keys based on farmer inputs
    and top SHAP risk factors. Returned as short structured advice items so the
    UI can translate them into 5 languages.
    """
    advice = []

    if loss_pct < 15:
        advice.append("risk_low_ok")
    elif loss_pct < 30:
        advice.append("risk_med_watch")
    else:
        advice.append("risk_high_urgent")

    temp = input_data.get("temperature_c", 25)
    humidity = input_data.get("humidity_pct", 60)
    moisture = input_data.get("moisture_pct", 15)
    storage_type = input_data.get("storage_type", "Open")
    packaging_type = input_data.get("packaging_type", "Sacks")
    storage_days = input_data.get("storage_days", 5)
    transport_hours = input_data.get("transport_hours", 6)

    if temp > 26:
        advice.append("high_temp")
    if humidity > 70:
        advice.append("high_humidity")
    if moisture > 18:
        advice.append("high_moisture")
    if storage_type == "Open":
        advice.append("upgrade_storage")
    if packaging_type == "Sacks":
        advice.append("upgrade_packaging")
    if storage_days > 10:
        advice.append("sell_earlier")
    if transport_hours > 12:
        advice.append("faster_transport")

    return advice