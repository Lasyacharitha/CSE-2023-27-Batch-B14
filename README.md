# AgriWaste AI: Post-Harvest Crop Loss Prediction Using Classical & Quantum ML

An accessible, multilingual, pure-software decision-support system for farmers to predict post-harvest crop loss, assess spoilage risk, understand key risk factors via SHAP, and receive actionable preventive advice.

## Features
- **Classical ML Regression & Classification:** Random Forest & XGBoost to predict expected loss % and quantity.
- **Quantum ML Benchmarking:** Qiskit / PennyLane Quantum-Kernel SVM (QSVM) or VQC compared against classical models on a simulator.
- **Explainable AI (SHAP):** Clear explanations of contributing factors.
- **Farmer-Friendly UI:** Icon-driven, high-contrast interface designed for low-literacy accessibility in **5 languages**: English, Telugu, Hindi, Kannada, and Tamil.
- **What-If Analysis:** Interactive sliders to test how faster transport or better storage reduces crop loss.

## Setup
```bash
pip install -r requirements.txt
streamlit run app/main.py
```
