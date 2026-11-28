# Tomato Weight-Loss Dataset Integrity Audit

## Source
- File: Figure6_data.xlsx
- Worksheet: weight
- Initial observations: 94 (Day 0)
- Final observations: 187 (Day 14)

## Negative Weight Differences
- Negative differences: 33
- Zero differences: 0
- Missing differences: 0
- All 33 negative differences are present in the original Excel source.

Negative values were preserved. They must not automatically be treated as
valid weight gains or converted to zero.

## Duplicate Observations
The processed dataset contains 9 exact duplicate rows.
Repeated observations are also present in the original source.
Without sample identifiers, duplicates cannot automatically be classified
as accidental records.

## Confirmed Formula Pairing Error
Excel row 259:
- Day 14 treatment: C2
- Final weight: 103 g
- Formula reference: =E71-E259
- Referenced Day 0 treatment: C1
- Calculated difference: -42 g
- Calculated percentage: -68.852459%

The formula references a different treatment group.

The correct initial observation cannot be established confidently without
sample identifiers. No automatic correction has been applied.

## Conclusion
The original source contains at least one confirmed treatment-pairing error.
The original workbook is preserved unchanged.

The tomato dataset should be treated as exploratory experimental data,
not as fully validated ground-truth training data for crop-loss prediction.
