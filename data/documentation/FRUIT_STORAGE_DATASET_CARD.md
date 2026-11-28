# Fruit Storage Environmental Dataset - Data Card

## Source and purpose

Dataset: Fruit Spoilage Prediction
Source: Mendeley Data
Project context: IoT-enabled cold storage for smallholder farmers in Uganda.

The dataset is intended to classify whether cold-storage environmental
conditions are optimal or suboptimal for spoilage prevention.

## Original variables

| Variable | Description |
|---|---|
| Fruit | Fruit category |
| Temp | Temperature (°C) |
| Humid (%) | Relative humidity (%) |
| Light (Fux) | Light intensity (Lux; source spelling requires correction) |
| CO2 (pmm) | Carbon dioxide concentration (ppm; source spelling requires correction) |
| Class | GOOD/BAD environmental-condition classification |

## Initial inspection

- Data rows: 10,995
- Columns: 6
- Missing values: 0
- Exact duplicate rows: 2,880
- Distinct feature combinations: 8,115
- Fruit categories: 4
- Normalized classes: GOOD and BAD

## Target interpretation

The target represents environmental-condition suitability.
It is not a directly measured post-harvest weight-loss percentage.

## Limitations

1. No actual weight-loss percentage is provided.
2. No storage-duration variable is identified.
3. No independent sensor-observation identifiers are identified.
4. No timestamps are identified.
5. Duplicate records require investigation before modelling.
6. The exact methodology used to assign GOOD/BAD labels requires verification.
7. Independent experimental validation is not established by the dataset description.

## Intended project use

Supplementary environmental-condition risk classification.

This dataset must not be presented as a direct crop weight-loss
prediction dataset.

## Modelling precautions

- Preserve the original CSV.
- Investigate repeated records before deciding how to handle them.
- Avoid claiming that distinct feature combinations are independent
  physical observations.
- Avoid claiming generalization to all Indian crops or storage systems.
- Evaluate models using an appropriate validation strategy.
- Clearly distinguish environmental classification from weight-loss prediction.
