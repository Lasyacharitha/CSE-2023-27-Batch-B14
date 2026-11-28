# Classical Machine Learning Model Comparison

## Dataset
Mendeley Fruit Storage Environment Classification Dataset.

Target:
- BAD: Suboptimal environmental conditions
- GOOD: Optimal environmental conditions

Models:
1. Random Forest
2. XGBoost

## 1. Five-Fold Cross-Validation

| Metric | Random Forest | XGBoost |
|---|---:|---:|
| Accuracy | 99.85% | 99.49% |
| Balanced Accuracy | 99.85% | 99.50% |
| BAD F1-score | 99.83% | 99.42% |

These results represent internal classification performance.

## 2. Leave-One-Fruit-Out Validation

| Fruit | RF Balanced Accuracy | XGBoost Balanced Accuracy |
|---|---:|---:|
| Banana | 63.92% | 62.73% |
| Orange | 71.92% | 90.74% |
| Pineapple | 36.97% | 33.62% |
| Tomato | 70.61% | 63.36% |

## 3. Interpretation

- Random Forest performs better on three of the four held-out fruit categories.
- XGBoost performs particularly well on the held-out Orange category.
- Both models show poor generalization to Pineapple.
- Neither model demonstrates consistently reliable transfer across all unseen fruit types.
- Random Forest is provisionally retained as the classical baseline.

## 4. Research Limitations

1. The dataset predicts environmental condition classes, not measured crop-loss percentages.
2. Actual weight loss and shelf-life labels are unavailable.
3. Sensor identifiers and timestamps are unavailable.
4. The label-generation methodology needs further verification.
5. Random row-based cross-validation may overestimate generalization because independent sampling units are unknown.
6. LOFO results demonstrate that performance varies substantially across fruit types.

## 5. Conclusion

Random Forest and XGBoost demonstrate high internal classification
performance but inconsistent generalization to unseen fruit categories.

Random Forest is selected provisionally as the classical baseline
for subsequent experimental comparison.

These results cannot be interpreted as validated post-harvest
crop-loss prediction.

Further research using measured crop-loss outcomes and
independently collected storage observations is required.
