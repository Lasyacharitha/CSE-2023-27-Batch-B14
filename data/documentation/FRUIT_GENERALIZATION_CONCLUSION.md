# Fruit Storage Environment Dataset: Generalization Conclusion

## Dataset
Mendeley fruit storage environment classification dataset.

Target:
- GOOD: Optimal environmental conditions
- BAD: Suboptimal environmental conditions

Features:
- Temperature
- Humidity
- Light intensity
- CO2 concentration

## Evaluation methods

1. Stratified 5-fold cross-validation.
2. Leave-One-Fruit-Out (LOFO) validation.
3. Majority-class baseline comparison.
4. Feature ablation (with and without light intensity).

## Results

### Historical Stratified 5-fold cross-validation

| Configuration | Accuracy |
|---|---:|
| All features | 99.85% |
| Without light | 95.88% |

These are historical exploratory results. The original model
configuration, validation folds and prediction files are unavailable.
They have not been independently reproduced.

They represent internal classification performance and do not
establish real-world spoilage prediction accuracy. Current
reproducible results are documented in
REPRODUCIBLE_CLASSICAL_COMPARISON.md.

### Leave-One-Fruit-Out validation

| Fruit | RF Accuracy | RF Balanced Accuracy | RF BAD F1 | Baseline Accuracy |
|---|---:|---:|---:|---:|
| Banana | 52.76% | 63.92% | 0.5860 | 66.09% |
| Orange | 74.00% | 71.92% | 0.6096 | 53.69% |
| Pineapple | 37.48% | 36.97% | 0.1519 | 51.01% |
| Tomato | 73.18% | 70.61% | 0.6272 | 57.15% |

Baseline balanced accuracy: 50% for all four fruits.

## Interpretation

- Random cross-validation gives very high internal classification scores.
- Leave-One-Fruit-Out validation shows weaker and inconsistent transfer to unseen fruit types.
- Orange and tomato perform better than their majority-class baselines.
- Banana has better balanced accuracy but lower overall accuracy than its baseline.
- Pineapple generalization is poor.
- Light intensity has a substantial influence on classification performance.

## Limitations

1. The dataset does not contain measured post-harvest weight-loss percentages.
2. It does not provide actual shelf-life measurements.
3. Sensor IDs, timestamps, and independent physical sample identifiers are unavailable.
4. The label-generation methodology requires further verification.
5. Distinct feature combinations cannot automatically be treated as independent physical observations.
6. The results should not be interpreted as validated real-world spoilage prediction.

## Conclusion

The dataset is useful for exploratory fruit-storage environmental
classification and investigating environmental patterns.

However, its current evidence does not establish reliable
generalization across unseen fruit types or direct prediction of
post-harvest crop loss.

Further validation with measured crop-loss and storage-outcome
observations is required.

