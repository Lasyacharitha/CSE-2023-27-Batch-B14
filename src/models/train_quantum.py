# Step 4: Train Quantum-Kernel SVM / VQC using Qiskit/PennyLane simulator
import json
import os
import time
import joblib
import numpy as np
from qiskit.circuit.library import ZZFeatureMap
from qiskit_machine_learning.kernels import FidelityQuantumKernel
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.svm import SVC

PROCESSED_PATH = "data/processed/dataset_splits.npz"
MODEL_DIR = "models/quantum"
os.makedirs(MODEL_DIR, exist_ok=True)


def get_stratified_subset(X, y, n_samples: int, seed: int = 42):
    """Selects a balanced subset so quantum simulation runs quickly on CPU."""
    if len(X) <= n_samples:
        return X, y
    splitter = StratifiedShuffleSplit(n_splits=1, train_size=n_samples, random_state=seed)
    idx, _ = next(splitter.split(X, y))
    return X[idx], y[idx]


def evaluate_model(preds, y_true, name: str, elapsed_ms: float):
    acc = accuracy_score(y_true, preds)
    prec = precision_score(y_true, preds, average="weighted", zero_division=0)
    rec = recall_score(y_true, preds, average="weighted", zero_division=0)
    f1 = f1_score(y_true, preds, average="weighted", zero_division=0)

    print(f"[{name}] Acc: {acc:.4f} | F1: {f1:.4f} | Recall: {rec:.4f} | Time: {elapsed_ms:.2f} ms")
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
    X_train_q_full = data["X_train_q"]
    X_test_q_full = data["X_test_q"]
    y_train_full = data["y_clf_train"]
    y_test_full = data["y_clf_test"]

    # Balanced subset for fast, reliable local quantum kernel simulation
    X_train_q, y_train = get_stratified_subset(X_train_q_full, y_train_full, n_samples=160)
    X_test_q, y_test = get_stratified_subset(X_test_q_full, y_test_full, n_samples=80)

    results = []

    # 1. Classical RBF SVM on the EXACT SAME 4 PCA features (fair baseline)
    print("Training Classical SVM (RBF) on 4 PCA features...")
    c_svm = SVC(kernel="rbf", random_state=42)
    c_svm.fit(X_train_q, y_train)
    start = time.perf_counter()
    c_preds = c_svm.predict(X_test_q)
    c_time_ms = (time.perf_counter() - start) * 1000
    results.append(evaluate_model(c_preds, y_test, "Classical SVM (4 PCA)", c_time_ms))
    joblib.dump(c_svm, os.path.join(MODEL_DIR, "classical_svm_pca.pkl"))

    # 2. Quantum-Kernel SVM (QSVM) using 4-qubit ZZFeatureMap
    print("\nBuilding 4-qubit ZZFeatureMap & computing quantum kernel matrix...")
    print("(This takes ~20-60 seconds on a laptop CPU. Please wait...)")

    feature_map = ZZFeatureMap(feature_dimension=4, reps=2, entanglement="linear")
    quantum_kernel = FidelityQuantumKernel(feature_map=feature_map)

    t0 = time.perf_counter()
    K_train = quantum_kernel.evaluate(x_vec=X_train_q)
    K_test = quantum_kernel.evaluate(x_vec=X_test_q, y_vec=X_train_q)
    kernel_eval_ms = (time.perf_counter() - t0) * 1000

    qsvm = SVC(kernel="precomputed", random_state=42)
    qsvm.fit(K_train, y_train)

    t1 = time.perf_counter()
    q_preds = qsvm.predict(K_test)
    predict_ms = (time.perf_counter() - t1) * 1000

    results.append(evaluate_model(q_preds, y_test, "Quantum-Kernel SVM (4 qubits)", kernel_eval_ms + predict_ms))

    # Save QSVM model, training support features, kernel matrices & circuit text
    joblib.dump({
        "qsvm": qsvm,
        "X_train_q": X_train_q,
        "y_train": y_train,
        "X_test_q": X_test_q,
        "y_test": y_test,
        "K_train": K_train,
        "K_test": K_test,
    }, os.path.join(MODEL_DIR, "qsvm_artifacts.pkl"))

    with open(os.path.join(MODEL_DIR, "quantum_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\nSaved Quantum-Kernel SVM artifacts and metrics to {MODEL_DIR}/")


if __name__ == "__main__":
    main()