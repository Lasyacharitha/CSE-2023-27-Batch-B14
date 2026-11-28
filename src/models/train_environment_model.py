from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_FILE = PROJECT_DIR / "data/processed/fruit_storage_environment_unique.csv"
MODEL_DIR = PROJECT_DIR / "models"

FEATURES = ["Temp", "Humid (%)", "Light (Fux)", "CO2 (pmm)"]

def main():
    df = pd.read_csv(DATA_FILE)

    X = df[FEATURES]
    y = (df["Class"] == "GOOD").astype(int)

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )

    model.fit(X, y)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        {"model": model, "features": FEATURES},
        MODEL_DIR / "environment_model.joblib"
    )

    print("Environment model trained and saved successfully.")
    print("Training records:", len(df))
    print("Features:", FEATURES)
    print("Model:", MODEL_DIR / "environment_model.joblib")

if __name__ == "__main__":
    main()
