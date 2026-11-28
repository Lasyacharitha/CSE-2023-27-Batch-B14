from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)
from sklearn.preprocessing import LabelEncoder


PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_FILE = (
    PROJECT_DIR / "data" / "processed" /
    "fruit_storage_environment_unique.csv"
)

OUTPUT_DIR = PROJECT_DIR / "reports"


def main():

    df = pd.read_csv(DATA_FILE)

    features = ["Temp", "Humid (%)", "Light (Fux)", "CO2 (pmm)"]

    X = df[features]

    # BAD = 0, GOOD = 1
    y = (df["Class"] == "GOOD").astype(int)

    fruit_class = df["Fruit"] + "_" + df["Class"]
    stratified_labels = LabelEncoder().fit_transform(fruit_class)

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    folds = list(cv.split(X, stratified_labels))

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )

    predictions = cross_val_predict(
        model,
        X,
        y,
        cv=folds
    )

    print("\nRANDOM FOREST - FIVE-FOLD CROSS-VALIDATION")
    print("=" * 60)

    print("Accuracy:", round(accuracy_score(y, predictions), 4))
    print("Balanced Accuracy:", round(
        balanced_accuracy_score(y, predictions), 4
    ))
    print("BAD Precision:", round(
        precision_score(y, predictions, pos_label=0), 4
    ))
    print("BAD Recall:", round(
        recall_score(y, predictions, pos_label=0), 4
    ))
    print("BAD F1:", round(
        f1_score(y, predictions, pos_label=0), 4
    ))

    print("\nConfusion Matrix [BAD, GOOD]:")
    print(confusion_matrix(y, predictions, labels=[0, 1]))

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results = df[["Fruit", "Class"]].copy()
    results["Predicted_Class"] = [
        "GOOD" if prediction == 1 else "BAD"
        for prediction in predictions
    ]

    results.to_csv(
        OUTPUT_DIR / "random_forest_5fold_predictions.csv",
        index=False
    )

    print("\nSaved cross-validation predictions.")


if __name__ == "__main__":
    main()
