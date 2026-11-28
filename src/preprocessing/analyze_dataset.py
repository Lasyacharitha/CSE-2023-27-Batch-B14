from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = PROJECT_DIR / "data/processed/crop_loss_cleaned.csv"
REPORT_DIR = PROJECT_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_FILE)


# 1. Dataset overview
print("\n========== DATASET OVERVIEW ==========")
print("Total records:", len(df))
print("\nCategories:")
print(df["category"].value_counts())


# 2. Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df[["farm_loss_percent", "market_loss_percent"]].describe())


# 3. Average loss by category
print("\n========== AVERAGE LOSS BY CATEGORY ==========")
category_loss = df.groupby("category")[
    ["farm_loss_percent", "market_loss_percent"]
].mean()

print(category_loss.round(2))


# 4. Highest-loss crops
print("\n========== TOP 5 CROPS BY FARM LOSS ==========")
print(
    df.nlargest(5, "farm_loss_percent")[
        ["crop", "farm_loss_percent"]
    ]
)

print("\n========== TOP 5 CROPS BY MARKET LOSS ==========")
print(
    df.nlargest(5, "market_loss_percent")[
        ["crop", "market_loss_percent"]
    ]
)
# 5. Correlation
print("\n========== CORRELATION ==========")
print(df[["farm_loss_percent", "market_loss_percent"]].corr())


# 6. Visualizations
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x="category", y="farm_loss_percent")
plt.title("Farm-Level Post-Harvest Loss by Category")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(REPORT_DIR / "farm_loss_by_category.png", dpi=300)
plt.close()


plt.figure(figsize=(10, 6))
sns.barplot(data=df, x="category", y="market_loss_percent")
plt.title("Market-Level Post-Harvest Loss by Category")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(REPORT_DIR / "market_loss_by_category.png", dpi=300)
plt.close()




print("\nAnalysis completed successfully!")
print("Visualizations saved in:", REPORT_DIR)
