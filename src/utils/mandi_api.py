import os
import requests

DATA_GOV_RESOURCE_URL = (
    "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
)
KEYLESS_MANDI_API_URL = "https://mandi-api.onrender.com/v1/prices"
KEYLESS_STATES = {"Maharashtra", "Uttar Pradesh", "Punjab", "Madhya Pradesh", "Karnataka"}

# Typical modal prices (INR per quintal = 100 kg) used as offline/no-key fallback
FALLBACK_PRICES_PER_QUINTAL = {
    "Tomato": 2400,
    "Onion": 2800,
    "Potato": 1900,
    "Banana": 2200,
    "Mango": 6500,
    "Grapes": 5800,
    "Apple": 8500,
    "Chilli": 14000,
    "Brinjal": 2100,
    "Cabbage": 1400,
    "Carrot": 2600,
    "Rice": 3200,
    "Wheat": 2500,
    "Groundnut": 6400,
    "Cotton": 7100,
}

# Approximate daily storage cost (INR per kg per day)
STORAGE_COST_PER_KG_DAY = {
    "Open": 0.0,
    "Ventilated": 0.08,
    "Cold Storage": 0.25,
}


def get_mandi_price(state: str, district: str, commodity: str, api_key: str | None = None):
    """
    Fetch min, max, and modal mandi price (INR per quintal) from data.gov.in Agmarknet API.
    Falls back to the keyless Mandi API for supported states, then reference offline prices.
    Returns: (min_price, max_price, modal_price, source_label)
    """
    key = api_key or os.getenv("DATA_GOV_API_KEY")

    # 1. Official data.gov.in Agmarknet API (if key is set)
    if key:
        attempts = []
        if district:
            attempts.append({"state": state, "district": district, "commodity": commodity})
        attempts.append({"state": state, "commodity": commodity})

        for f in attempts:
            params = {"api-key": key, "format": "json", "limit": 5}
            for k, v in f.items():
                params[f"filters[{k}]"] = v
            try:
                resp = requests.get(DATA_GOV_RESOURCE_URL, params=params, timeout=6)
                if resp.status_code == 200:
                    records = resp.json().get("records", [])
                    if records:
                        r = records[0]
                        min_p = float(r.get("min_price", 0))
                        max_p = float(r.get("max_price", 0))
                        modal_p = float(r.get("modal_price", 0))
                        if modal_p > 0:
                            scope = r.get("district", state)
                            date_str = r.get("arrival_date", "")
                            return min_p, max_p, modal_p, f"Live Agmarknet ({scope} {date_str})".strip()
            except Exception:
                pass

    # 2. Keyless REST API fallback (for 5 supported states)
    if state in KEYLESS_STATES:
        try:
            resp = requests.get(
                KEYLESS_MANDI_API_URL,
                params={"state": state, "commodity": commodity},
                timeout=6,
            )
            if resp.status_code == 200:
                data = resp.json()
                records = data if isinstance(data, list) else data.get("data", data.get("prices", []))
                if records:
                    r = records[0]
                    min_p = float(r.get("min_price", r.get("minPrice", 0)))
                    max_p = float(r.get("max_price", r.get("maxPrice", 0)))
                    modal_p = float(r.get("modal_price", r.get("modalPrice", 0)))
                    if modal_p > 0:
                        return min_p, max_p, modal_p, f"Live Mandi API ({state})"
        except Exception:
            pass

    # 3. Offline reference fallback
    base = float(FALLBACK_PRICES_PER_QUINTAL.get(commodity, 2500))
    return round(base * 0.88), round(base * 1.12), round(base), "Reference Mandi Price (Offline)"


def evaluate_sell_vs_store(
    quantity_kg: float,
    loss_kg: float,
    modal_price_per_quintal: float,
    storage_type: str,
    storage_days: int,
    expected_price_change_pct: float = 0.0,
):
    """
    Compare selling today vs. storing for `storage_days`.
    """
    price_per_kg_now = modal_price_per_quintal / 100.0
    price_per_kg_later = price_per_kg_now * (1.0 + expected_price_change_pct / 100.0)

    sell_now_value = quantity_kg * price_per_kg_now
    remaining_kg = max(0.0, quantity_kg - loss_kg)
    storage_cost = quantity_kg * STORAGE_COST_PER_KG_DAY.get(storage_type, 0.1) * storage_days
    store_later_value = (remaining_kg * price_per_kg_later) - storage_cost

    net_diff = store_later_value - sell_now_value
    decision = "STORE" if net_diff > 0 else "SELL NOW"

    return {
        "price_per_kg_now": round(price_per_kg_now, 2),
        "price_per_kg_later": round(price_per_kg_later, 2),
        "sell_now_value": round(sell_now_value, 0),
        "storage_cost": round(storage_cost, 0),
        "loss_value": round(loss_kg * price_per_kg_now, 0),
        "store_later_value": round(store_later_value, 0),
        "net_diff": round(net_diff, 0),
        "decision": decision,
    }