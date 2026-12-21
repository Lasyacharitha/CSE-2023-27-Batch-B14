# Step 2: Data loading, cleaning, encoding, and PCA reduction for QML
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler

# Paths
RAW_PATH = "data/raw/crop_loss_data.csv"
PROCESSED_DIR = "data/processed"
os.makedirs("data/raw", exist_ok=True)
os.makedirs(PROCESSED_DIR, exist_ok=True)


def preprocess_and_save(df: pd.DataFrame):
    """Encodes features, splits data, and creates both Classical & Quantum datasets."""
    df_proc = df.copy()

    # Label encode categorical columns & save encoders for Streamlit app
    encoders = {}
    for col in ["crop_type", "storage_type", "packaging_type"]:
        le = LabelEncoder()
        df_proc[col] = le.fit_transform(df_proc[col])
        encoders[col] = le

    feature_cols = [
        "crop_type",
        "storage_type",
        "packaging_type",
        "temperature_c",
        "humidity_pct",
        "moisture_pct",
        "storage_days",
        "transport_hours",
        "quantity_kg",
    ]

    X = df_proc[feature_cols]
    y_reg = df_proc["loss_pct"]
    y_clf = df_proc["risk_level"]

    # Train/test split (80/20 stratified by risk level)
    X_train, X_test, y_reg_train, y_reg_test, y_clf_train, y_clf_test = train_test_split(
        X, y_reg, y_clf, test_size=0.2, random_state=42, stratify=y_clf
    )

    # Standardize for Classical ML
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # PCA (4 components) + MinMax [0, pi] for 4-qubit Quantum ML
    pca = PCA(n_components=4, random_state=42)
    X_train_pca = pca.fit_transform(X_train_scaled)
    X_test_pca = pca.transform(X_test_scaled)

    q_scaler = MinMaxScaler(feature_range=(0, np.pi))
    X_train_q = q_scaler.fit_transform(X_train_pca)
    X_test_q = q_scaler.transform(X_test_pca)

    # Save processed arrays and artifacts
    joblib.dump({
        "feature_cols": feature_cols,
        "encoders": encoders,
        "scaler": scaler,
        "pca": pca,
        "q_scaler": q_scaler,
    }, os.path.join(PROCESSED_DIR, "preprocessors.pkl"))

    np.savez(
        os.path.join(PROCESSED_DIR, "dataset_splits.npz"),
        X_train=X_train.values,
        X_test=X_test.values,
        X_train_scaled=X_train_scaled,
        X_test_scaled=X_test_scaled,
        X_train_q=X_train_q,
        X_test_q=X_test_q,
        y_reg_train=y_reg_train.values,
        y_reg_test=y_reg_test.values,
        y_clf_train=y_clf_train.values,
        y_clf_test=y_clf_test.values,
    )

    print("Saved processed splits & preprocessors to data/processed/")
    print("Risk distribution (0=Low, 1=Medium, 2=High):")
    print(df["risk_label"].value_counts().to_dict())


if __name__ == "__main__":
    if not os.path.exists(RAW_PATH):
        raise FileNotFoundError(
            f"{RAW_PATH} not found. Please place your downloaded crop_loss_data.csv in data/raw/."
        )

    df = pd.read_csv(RAW_PATH)
    print(f"Loaded dataset: {RAW_PATH} ({len(df)} rows)")
    preprocess_and_save(df)