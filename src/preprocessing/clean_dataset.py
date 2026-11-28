import csv
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_DIR / "data" / "raw" /
    "NABCONS Study Assesses Post-Harvest Losses Across 54 Crops During 2020–22.csv"
)

OUTPUT_FILE = (
    PROJECT_DIR / "data" / "processed" / "crop_loss_cleaned.csv"
)

CATEGORY_MAP = {
    "Cereals": "Cereals",
    "Pulses": "Pulses",
    "Oilseeds": "Oilseeds",
    "Fruits": "Fruits",
    "Vegetables": "Vegetables",
    "Plantation": "Plantation and spices"
}

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    rows = list(csv.reader(file))

# Locate the exact Annexure-II table
header_index = None

for i, row in enumerate(rows):
    values = [v.strip() for v in row]
    if "Category" in values and "Crops" in values:
        header_index = i
        break

if header_index is None:
    raise ValueError("Annexure-II table header not found.")

records = []
current_category = None

for row in rows[header_index + 1:]:

    values = [v.strip() for v in row]

    # Stop before non-crop commodities
    if values and values[0] == "Milk":
        break

    # Stop at the end of the table
    if any("*****" in value for value in values):
        break

    if not values:
        continue

    # Update category
    if values[0] in CATEGORY_MAP:
        current_category = CATEGORY_MAP[values[0]]

    if current_category is None:
        continue

    # Standard layout: crop, farm loss, market loss
    if len(values) >= 4 and values[1]:
        crop_index = 1
        farm_index = 2
        market_index = 3

    # Alternate layout used for Capsicum, Okra and plantation crops
    elif len(values) >= 5 and values[2]:
        crop_index = 2
        farm_index = 3
        market_index = 4

    else:
        continue

    crop = values[crop_index]

    try:
        farm_loss = float(values[farm_index])
        market_loss = float(values[market_index])
    except ValueError:
        continue

    if crop and crop != "-":
        records.append({
            "category": current_category,
            "crop": crop,
            "farm_loss_percent": farm_loss,
            "market_loss_percent": market_loss
        })

df = pd.DataFrame(records)

if df["crop"].duplicated().any():
    raise ValueError("Duplicate crop records detected.")

if len(df) != 48:
    raise ValueError(
        f"Expected 48 crop records, but extracted {len(df)}. "
        "Please verify the source table."
    )

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

print("\nDataset extraction completed successfully!")
print("Total crop records:", len(df))

print("\nCategory distribution:")
print(df["category"].value_counts())

print("\nExtracted crop records:")
print(df.to_string(index=False))

print("\nSaved to:", OUTPUT_FILE)
