# XGBoost Reproducibility Record

## Dataset
Mendeley Fruit Storage Environmental Classification Dataset.

- Processed observations: 8,115
- GOOD: 4,569
- BAD: 3,546
- Features: Temp, Humid (%), Light (Fux), CO2 (pmm)

## Software
- XGBoost: 3.4.1

## Model Configuration
- Estimators: 100
- Maximum depth: 6
- Learning rate: 0.3
- Random state: 42
- Evaluation metric: logloss
- Validation: Five-fold stratified cross-validation
- Stratification: Fruit and class combinations

These are the parameters used in the current reproducible implementation.
They are not verified as the original experiment's parameters.

## Results
- Accuracy: 99.54%
- Balanced accuracy: 99.56%
- BAD precision: 99.27%
- BAD recall: 99.69%
- BAD F1: 99.48%

## Output
reports/xgboost_5fold_predictions.csv

## Interpretation
The model demonstrates high internal environmental-condition
classification performance.

The results do not establish actual crop-loss prediction
or reliable generalization to unseen fruit categories.
