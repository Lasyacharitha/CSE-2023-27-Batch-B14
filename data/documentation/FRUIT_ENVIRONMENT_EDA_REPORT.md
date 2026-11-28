# Fruit Storage Environmental Classification - EDA

## Dataset
Mendeley Data - Fruit Storage Environmental Dataset

## Preprocessing
- Original records: 10,995
- Unique feature-label combinations: 8,115
- Repeated records excluded: 2,880
- Missing values: 0
- GOOD records: 4,569
- BAD records: 3,546

## Features
- Fruit
- Temperature
- Humidity
- Light intensity
- CO2 concentration

## Exploratory Findings
- Classification patterns vary across fruit types.
- Temperature and humidity combinations show different BAD-label proportions.
- Some environmental combinations have high sample counts and concentrated labels.
- Small groups with fewer than 10 observations require cautious interpretation.
- Light intensity has a strong association with the BAD classification.

## Preliminary Random Forest Results
- All features accuracy: 99.82%
- Without light intensity accuracy: 96.24%

## Limitations
- Exact GOOD/BAD label-generation methodology requires further verification.
- Actual fruit weight loss and shelf-life outcomes are not included.
- Repeated records were removed, but independent physical observations cannot be verified.
- Random train/test evaluation is exploratory and does not establish real-world generalization.

## Intended Use
This dataset is used for experimental environmental-condition classification.
It is not treated as direct ground truth for post-harvest loss percentage prediction.
