# Step 3: Train Random Forest & XGBoost regression/classification models
import json
import os
import time
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
)
from xgboost import XGBClassifier, XGBRegressor

PROCESSED_PATH = "data/processed/dataset_splits.npz"
MODEL_DIR = "models/classical"
os.makedirs(MODEL_DIR, exist_ok=True)


def evaluate_regression(model, X_test, y_test, name: str):
    start = time.perf_counter()
    preds = model.predict(X_test)
    elapsed_ms = (time.perf_counter() - start) * 1000

    mae = mean_absolute_error(y_test, preds)
    rmse = np.sqrt(mean_squared_error(y_test, preds))
    r2 = r2_score(y_test, preds)

    print(f"[{name} - Regression] MAE: {mae:.2f}% | RMSE: {rmse:.2f}% | R2: {r2:.4f} | Inference: {elapsed_ms:.2f} ms")
    return {
        "model": name,
        "task": "regression",
        "mae": round(float(mae), 4),
        "rmse": round(float(rmse), 4),
        "r2": round(float(r2), 4),
        "inference_time_ms": round(float(elapsed_ms), 4),
    }


def evaluate_classification(model, X_test, y_test, name: str):
    start = time.perf_counter()
    preds = model.predict(X_test)
    elapsed_ms = (time.perf_counter() - start) * 1000

    acc = accuracy_score(y_test, preds)
    prec = precision_score(y_test, preds, average="weighted", zero_division=0)
    rec = recall_score(y_test, preds, average="weighted", zero_division=0)
    f1 = f1_score(y_test, preds, average="weighted", zero_division=0)

    print(f"[{name} - Classification] Acc: {acc:.4f} | F1: {f1:.4f} | Recall: {rec:.4f} | Inference: {elapsed_ms:.2f} ms")
    return {
        "model": name,
        "task": "classification",
        "accuracy": round(float(acc), 4),
        "precision": round(float(prec), 4),
        "recall": round(float(rec), 4),
        "f1_score": round(float(f1), 4),
        "inference_time_ms": round(float(elapsed_ms), 4),
    }


def main():
    data = np.load(PROCESSED_PATH)
    X_train = data["X_train_scaled"]
    X_test = data["X_test_scaled"]
    y_reg_train = data["y_reg_train"]
    y_reg_test = data["y_reg_test"]
    y_clf_train = data["y_clf_train"]
    y_clf_test = data["y_clf_test"]

    results = []

    # 1. Random Forest Regressor
    rf_reg = RandomForestRegressor(n_estimators=150, random_state=42, n_jobs=-1)
    rf_reg.fit(X_train, y_reg_train)
    results.append(evaluate_regression(rf_reg, X_test, y_reg_test, "Random Forest"))
    joblib.dump(rf_reg, os.path.join(MODEL_DIR, "rf_regressor.pkl"))

    # 2. XGBoost Regressor
    xgb_reg = XGBRegressor(n_estimators=150, learning_rate=0.08, max_depth=5, random_state=42)
    xgb_reg.fit(X_train, y_reg_train)
    results.append(evaluate_regression(xgb_reg, X_test, y_reg_test, "XGBoost"))
    joblib.dump(xgb_reg, os.path.join(MODEL_DIR, "xgb_regressor.pkl"))

    # 3. Random Forest Classifier
    rf_clf = RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1)
    rf_clf.fit(X_train, y_clf_train)
    results.append(evaluate_classification(rf_clf, X_test, y_clf_test, "Random Forest"))
    joblib.dump(rf_clf, os.path.join(MODEL_DIR, "rf_classifier.pkl"))

    # 4. XGBoost Classifier
    xgb_clf = XGBClassifier(
        n_estimators=150, learning_rate=0.08, max_depth=5, random_state=42, eval_metric="mlogloss"
    )
    xgb_clf.fit(X_train, y_clf_train)
    results.append(evaluate_classification(xgb_clf, X_test, y_clf_test, "XGBoost"))
    joblib.dump(xgb_clf, os.path.join(MODEL_DIR, "xgb_classifier.pkl"))

    # Save metrics JSON for dashboard benchmarking
    metrics_path = os.path.join(MODEL_DIR, "classical_metrics.json")
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\nSaved all classical models and metrics to {MODEL_DIR}/")


if __name__ == "__main__":
    main()