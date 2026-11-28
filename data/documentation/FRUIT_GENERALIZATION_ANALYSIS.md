# Fruit-Type Generalization Analysis

## Experiment
Leave-One-Fruit-Out Validation using Random Forest.

## Results

| Unseen Fruit | Test Samples | Accuracy | BAD F1 |
|---|---:|---:|---:|
| Banana | 1268 | 52.76% | 58.60% |
| Orange | 2438 | 74.00% | 60.96% |
| Pineapple | 1590 | 37.48% | 15.19% |
| Tomato | 2819 | 73.18% | 62.72% |

## Comparison
- Five-fold stratified cross-validation accuracy: 99.85%.
- Leave-One-Fruit-Out accuracy varies substantially across fruit types.

## Observations
- Performance on familiar fruit types is substantially higher.
- Generalization to an unseen fruit type is limited.
- Pineapple has the weakest unseen-fruit performance.
- Fruit-specific environmental relationships may affect model transferability.

## Research Limitation
The experiment uses environmental-condition labels, not directly measured
spoilage or post-harvest loss outcomes.

The dataset does not establish real-world generalization across independent
storage facilities, regions, seasons, or sensor deployments.

## Conclusion
High internal cross-validation performance does not guarantee
generalization to unseen fruit types. Fruit-specific validation is
therefore important when evaluating environmental-condition classifiers.
