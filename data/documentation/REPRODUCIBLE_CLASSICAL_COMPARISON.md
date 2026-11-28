# Reproducible Classical ML Model Comparison

## Dataset
Mendeley Fruit Storage Environmental Classification Dataset.

- Original observations: 10,995
- Deduplicated observations: 8,115
- GOOD: 4,569
- BAD: 3,546
- Input features: Temperature, Humidity, Light intensity and CO2
- Target: Environmental condition (GOOD/BAD)

## Validation Method
- Five-fold stratified cross-validation
- Random state: 42
- Stratification based on fruit and class combinations
- Both models use the same dataset and validation folds.

## Model Results

| Metric | Random Forest | XGBoost |
|---|---:|---:|
| Accuracy | 99.61% | 99.54% |
| Balanced Accuracy | 99.62% | 99.56% |
| BAD Precision | 99.35% | 99.27% |
| BAD Recall | 99.75% | 99.69% |
| BAD F1 | 99.55% | 99.48% |

## Implementations

- Random Forest: src/models/random_forest.py
- XGBoost: src/models/xgboost_model.py

## Prediction Outputs

- reports/random_forest_5fold_predictions.csv
- reports/xgboost_5fold_predictions.csv

## Leave-One-Fruit-Out Validation

The following results are from the previously documented
fruit-wise generalization experiment.

| Fruit | RF Balanced Accuracy | XGBoost Balanced Accuracy |
|---|---:|---:|
| Banana | 63.92% | 62.73% |
| Orange | 71.92% | 90.74% |
| Pineapple | 36.97% | 33.62% |
| Tomato | 70.61% | 63.36% |

These results are separate from the five-fold cross-validation
results above. They show inconsistent performance on unseen
fruit categories, particularly Pineapple.

## Interpretation

Random Forest achieved slightly higher scores than XGBoost
in the current reproducible experiment.

The difference is small and does not establish universal
superiority of either algorithm.

## Historical Results

Earlier reports recorded the following five-fold results:

| Metric | Random Forest | XGBoost |
|---|---:|---:|
| Accuracy | 99.85% | 99.49% |
| Balanced Accuracy | 99.85% | 99.50% |
| BAD F1-score | 99.83% | 99.42% |

These are historical, unverified results. The original model
configurations, validation folds and prediction files are
unavailable, so the values cannot be independently reproduced.

They are preserved for research traceability and must not be
confused with the current reproducible results reported above.

## Scientific Limitations

1. The target represents environmental condition classes,
   not measured post-harvest crop loss.
2. Actual weight-loss and shelf-life labels are unavailable.
3. Sensor IDs and timestamps are unavailable.
4. Independent sampling units cannot be verified.
5. Row-level cross-validation may overestimate performance.
6. Leave-One-Fruit-Out results show inconsistent transfer
   to unseen fruit categories.

## Conclusion

Both models demonstrate high internal classification performance.
However, their performance on unseen fruit categories is inconsistent.

These experiments provide classical environmental-classification
baselines for subsequent research. They do not demonstrate
validated crop-loss prediction or quantum advantage.
