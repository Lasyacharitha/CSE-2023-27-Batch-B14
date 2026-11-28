# Tomato Weight Pairing Audit

## Dataset
Figure6_data.xlsx - weight worksheet

## Formula validation

- Final observations: 187
- Control observations: 94
- Blanket observations: 93
- Formula mismatches: 0

The workbook calculates:

Weight difference = Initial weight - Final weight

Weight loss (%) = (Weight difference / Initial weight) * 100

## Treatment pairing validation

- Treatment mismatches: 1
- Initial row 71: C1
- Final row 259: C2
- All other treatment labels match their positional references.

## Initial measurement reuse

- Unique initial rows referenced: 94
- Initial rows 2-94 are referenced twice.
- Initial row 95 is referenced once.
- No initial row is referenced more than twice.

## Scientific limitations

1. The workbook does not provide independent fruit identifiers.
2. Positional formula references do not independently prove
   biological identity of individual fruit measurements.
3. One treatment-label mismatch requires investigation.
4. Negative weight-loss values require separate investigation.
5. Treatment-code meanings remain unverified.

## Decision

Preserve the original workbook without modification.

Use the measurements for qualified exploratory analysis only.
Do not treat all observations as independently verified
fruit-level machine-learning samples until the experimental
pairing and data structure are confirmed.
