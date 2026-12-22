CROP_PROFILES = {
    "Onion": {
        "baseline_loss_pct": 8.0,
        "ideal_temp": (20, 30),
        "ideal_humidity": (60, 70),
        "storage_mult": {"Open": 1.20, "Ventilated": 0.72, "Cold Storage": 2.40},
        "storage_warnings": {
            "Cold Storage": "⚠️ Onions in cold storage develop roots, sprout prematurely, and rot upon removal. Use dry, ventilated storage instead.",
            "Open": "⚠️ Open air exposure causes sunscald and moisture loss over time.",
        },
        "chilling_temp": None,
        "ideal_moisture": (10, 14),
    },
    "Tomato": {
        "baseline_loss_pct": 14.0,
        "ideal_temp": (10, 15),
        "ideal_humidity": (85, 95),
        "storage_mult": {"Open": 1.45, "Ventilated": 1.05, "Cold Storage": 0.65},
        "storage_warnings": {
            "Open": "⚠️ High heat accelerates ripening, softening, and fungal decay in tomatoes.",
        },
        "chilling_temp": 8.0,
        "ideal_moisture": (14, 18),
    },
    "Potato": {
        "baseline_loss_pct": 7.5,
        "ideal_temp": (4, 10),
        "ideal_humidity": (85, 95),
        "storage_mult": {"Open": 1.40, "Ventilated": 0.92, "Cold Storage": 0.68},
        "storage_warnings": {
            "Open": "⚠️ Light and heat cause greening (solanine), shrinkage, and sprouting.",
        },
        "chilling_temp": 3.0,
        "ideal_moisture": (14, 18),
    },
    "Banana": {
        "baseline_loss_pct": 15.0,
        "ideal_temp": (13, 15),
        "ideal_humidity": (85, 95),
        "storage_mult": {"Open": 1.35, "Ventilated": 1.00, "Cold Storage": 1.15},
        "storage_warnings": {
            "Cold Storage": "⚠️ Standard cold storage (<12°C) causes chilling injury (blackened skin & hard core) in bananas.",
        },
        "chilling_temp": 12.0,
        "ideal_moisture": (14, 18),
    },
    "Mango": {
        "baseline_loss_pct": 13.5,
        "ideal_temp": (10, 13),
        "ideal_humidity": (85, 90),
        "storage_mult": {"Open": 1.40, "Ventilated": 1.02, "Cold Storage": 0.72},
        "storage_warnings": {
            "Open": "⚠️ Heat rapidly triggers over-ripening, anthracnose, and sap burn.",
        },
        "chilling_temp": 9.0,
        "ideal_moisture": (14, 18),
    },
    "Grapes": {
        "baseline_loss_pct": 12.0,
        "ideal_temp": (0, 2),
        "ideal_humidity": (90, 95),
        "storage_mult": {"Open": 1.65, "Ventilated": 1.18, "Cold Storage": 0.55},
        "storage_warnings": {
            "Open": "⚠️ Grapes dehydrate and shatter rapidly outside cold storage.",
        },
        "chilling_temp": -1.0,
        "ideal_moisture": (14, 18),
    },
    "Apple": {
        "baseline_loss_pct": 6.5,
        "ideal_temp": (0, 4),
        "ideal_humidity": (90, 95),
        "storage_mult": {"Open": 1.50, "Ventilated": 1.05, "Cold Storage": 0.52},
        "storage_warnings": {
            "Open": "⚠️ Apples lose crispness and develop bitter pit/decay quickly in warm open air.",
        },
        "chilling_temp": -1.0,
        "ideal_moisture": (14, 18),
    },
    "Chilli": {
        "baseline_loss_pct": 9.5,
        "ideal_temp": (8, 12),
        "ideal_humidity": (85, 90),
        "storage_mult": {"Open": 1.30, "Ventilated": 0.90, "Cold Storage": 0.75},
        "storage_warnings": {
            "Open": "⚠️ Exposure to heat causes shriveling, color fade, and aflatoxin risk if damp.",
        },
        "chilling_temp": 7.0,
        "ideal_moisture": (10, 14),
    },
    "Brinjal": {
        "baseline_loss_pct": 12.5,
        "ideal_temp": (10, 12),
        "ideal_humidity": (90, 95),
        "storage_mult": {"Open": 1.40, "Ventilated": 1.05, "Cold Storage": 0.78},
        "storage_warnings": {
            "Open": "⚠️ Rapid water loss causes wrinkling and bitterness in open air.",
        },
        "chilling_temp": 9.0,
        "ideal_moisture": (14, 18),
    },
    "Cabbage": {
        "baseline_loss_pct": 11.0,
        "ideal_temp": (0, 2),
        "ideal_humidity": (95, 98),
        "storage_mult": {"Open": 1.45, "Ventilated": 1.02, "Cold Storage": 0.60},
        "storage_warnings": {
            "Open": "⚠️ Outer leaves wilt, yellow, and rot quickly without cooling.",
        },
        "chilling_temp": -1.0,
        "ideal_moisture": (14, 18),
    },
    "Carrot": {
        "baseline_loss_pct": 8.5,
        "ideal_temp": (0, 2),
        "ideal_humidity": (95, 98),
        "storage_mult": {"Open": 1.38, "Ventilated": 0.98, "Cold Storage": 0.58},
        "storage_warnings": {
            "Open": "⚠️ Carrots turn limp and woody quickly in dry, warm open air.",
        },
        "chilling_temp": -1.0,
        "ideal_moisture": (14, 18),
    },
    "Rice": {
        "baseline_loss_pct": 3.5,
        "ideal_temp": (15, 25),
        "ideal_humidity": (50, 65),
        "storage_mult": {"Open": 1.45, "Ventilated": 0.85, "Cold Storage": 1.15},
        "storage_warnings": {
            "Cold Storage": "⚠️ Cold storage is unnecessary for dry rice and risks condensation/mold if grain moisture is high.",
            "Open": "⚠️ Open storage exposes rice to moisture, weevils, and rodents.",
        },
        "chilling_temp": None,
        "ideal_moisture": (10, 14),
    },
    "Wheat": {
        "baseline_loss_pct": 3.0,
        "ideal_temp": (15, 25),
        "ideal_humidity": (50, 60),
        "storage_mult": {"Open": 1.40, "Ventilated": 0.85, "Cold Storage": 1.10},
        "storage_warnings": {
            "Cold Storage": "⚠️ Cold storage risks condensation and fungal growth on dry wheat grain.",
            "Open": "⚠️ Open storage increases pest, rain, and moisture spoilage.",
        },
        "chilling_temp": None,
        "ideal_moisture": (10, 13),
    },
    "Groundnut": {
        "baseline_loss_pct": 4.5,
        "ideal_temp": (10, 20),
        "ideal_humidity": (55, 65),
        "storage_mult": {"Open": 1.42, "Ventilated": 0.82, "Cold Storage": 1.10},
        "storage_warnings": {
            "Open": "⚠️ High humidity/moisture in open air triggers Aspergillus mold & aflatoxin contamination.",
            "Cold Storage": "⚠️ Excess condensation in cold rooms can cause mold on groundnuts.",
        },
        "chilling_temp": None,
        "ideal_moisture": (8, 10),
    },
    "Cotton": {
        "baseline_loss_pct": 2.5,
        "ideal_temp": (15, 28),
        "ideal_humidity": (45, 60),
        "storage_mult": {"Open": 1.35, "Ventilated": 0.82, "Cold Storage": 1.30},
        "storage_warnings": {
            "Cold Storage": "⚠️ Cold/humid storage causes fiber yellowing, dampness, and microbial damage in cotton.",
            "Open": "⚠️ Open storage exposes cotton lint to dust, rain, and discoloration.",
        },
        "chilling_temp": None,
        "ideal_moisture": (8, 10),
    },
}

DEFAULT_PROFILE = {
    "baseline_loss_pct": 9.0,
    "ideal_temp": (15, 25),
    "ideal_humidity": (60, 75),
    "storage_mult": {"Open": 1.25, "Ventilated": 0.95, "Cold Storage": 0.75},
    "storage_warnings": {},
    "chilling_temp": None,
    "ideal_moisture": (10, 16),
}


def compute_adaptive_crop_score(raw_input: dict, shap_factors: list[dict], ml_loss_pct: float = None) -> dict:
    """
    Computes a physiologically realistic post-harvest loss % for each crop,
    combining crop-specific baselines, storage compatibility, temperature/humidity/moisture
    penalties, and SHAP-derived weights.
    """
    crop = raw_input["crop_type"]
    storage = raw_input["storage_type"]
    temp = float(raw_input["temperature_c"])
    hum = float(raw_input["humidity_pct"])
    moisture = float(raw_input.get("moisture_pct", 14.0))
    days = int(raw_input.get("storage_days", 7))

    profile = CROP_PROFILES.get(crop, DEFAULT_PROFILE)
    baseline = profile["baseline_loss_pct"]

    warnings = []
    if storage in profile["storage_warnings"]:
        warnings.append(profile["storage_warnings"][storage])

    multipliers = {}

    # 1. Crop-specific storage suitability
    multipliers["storage_type"] = profile["storage_mult"].get(storage, 1.0)

    # 2. Temperature deviation + chilling injury check
    t_min, t_max = profile["ideal_temp"]
    chilling = profile.get("chilling_temp")
    if chilling is not None and temp < chilling:
        multipliers["temperature_c"] = 1.45 + min(0.6, (chilling - temp) * 0.06)
        warnings.append(f"⚠️ Chilling injury risk: {temp:.1f}°C is below {crop}'s safe threshold ({chilling}°C).")
    elif temp < t_min:
        multipliers["temperature_c"] = 1.0 + min(0.5, (t_min - temp) * 0.03)
    elif temp > t_max:
        multipliers["temperature_c"] = 1.0 + min(0.7, (temp - t_max) * 0.035)
    else:
        multipliers["temperature_c"] = 0.88

    # 3. Humidity deviation (e.g., sprouting/mold for Onion, Rice, Wheat, Groundnut, Cotton)
    h_min, h_max = profile["ideal_humidity"]
    if hum > h_max:
        extra = 0.045 if crop in {"Onion", "Rice", "Wheat", "Groundnut", "Cotton"} else 0.025
        multipliers["humidity_pct"] = 1.0 + min(0.85, (hum - h_max) * extra)
        if crop == "Onion":
            warnings.append(f"⚠️ High humidity ({hum:.0f}%) triggers rooting, sprouting, and neck rot in onions.")
        elif crop in {"Rice", "Wheat", "Groundnut", "Cotton"}:
            warnings.append(f"⚠️ High humidity ({hum:.0f}%) increases mold and insect infestation risk for {crop}.")
    elif hum < h_min:
        multipliers["humidity_pct"] = 1.0 + min(0.35, (h_min - hum) * 0.015)
    else:
        multipliers["humidity_pct"] = 0.90

    # 4. Moisture penalty for grains, legumes, onion & cotton
    m_min, m_max = profile.get("ideal_moisture", (10, 16))
    if moisture > m_max:
        m_mult = 1.0 + min(0.6, (moisture - m_max) * 0.06)
        if crop in {"Rice", "Wheat", "Groundnut", "Cotton", "Onion"}:
            warnings.append(f"⚠️ Excess moisture ({moisture:.1f}%) raises spoilage and fungal risk for {crop}.")
    else:
        m_mult = 0.95

    # 5. Duration scaling (longer storage compounds incompatible conditions)
    day_factor = 1.0 + max(0, days - 3) * (0.045 if multipliers["storage_type"] > 1.15 else 0.018)

    # Apply SHAP importance modulation
    shap_map = {f["feature"]: max(0.0, f["impact"]) for f in shap_factors}
    score = baseline * day_factor * m_mult
    applied_factors = []
    for feat, base_mult in multipliers.items():
        shap_weight = 1.0 + (shap_map.get(feat, 0.0) / 100.0)
        effective_mult = round(base_mult * shap_weight, 2)
        score *= effective_mult
        applied_factors.append({"feature": feat, "multiplier": effective_mult})

    final_loss_pct = round(min(65.0, max(1.5, score)), 1)

    return {
        "crop": crop,
        "baseline_loss_pct": baseline,
        "adaptive_loss_pct": final_loss_pct,
        "raw_ml_loss_pct": round(ml_loss_pct, 1) if ml_loss_pct is not None else None,
        "factors": applied_factors,
        "warnings": warnings,
    }