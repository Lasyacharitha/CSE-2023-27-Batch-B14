# Random Forest Reproducibility Record

## Dataset
Mendeley Fruit Storage Environmental Classification Dataset.

Processed dataset:
- File: fruit_storage_environment_unique.csv
- Rows: 8,115
- GOOD: 4,569
- BAD: 3,546
- Features: Temperature, Humidity, Light, CO2

## Previously Documented Experiment
Earlier reports recorded:
- Five-fold accuracy: 99.85%
- Exact model configuration: unavailable
- Original prediction file: unavailable
- Exact experiment code: unavailable

Therefore, the earlier result is retained as a historical result but is not claimed as independently reproduced.

## Reproducible Experiment
Script: src/models/random_forest.py

Configuration:
- Estimators: 200
- Random state: 42
- Class weight: balanced
- Validation: Five-fold stratified cross-validation
- Stratification: Fruit and class combinations

Results:
- Accuracy: 99.61%
- Balanced accuracy: 99.62%
- BAD precision: 99.35%
- BAD recall: 99.75%
- BAD F1: 99.55%

Prediction output:
reports/random_forest_5fold_predictions.csv

## Interpretation
The reproducible experiment demonstrates high internal environmental-condition classification performance.

The difference from the previously documented 99.85% result remains unexplained because the original configuration and predictions are unavailable.

These results do not establish measured post-harvest crop-loss prediction or generalization to unseen fruit categories.
