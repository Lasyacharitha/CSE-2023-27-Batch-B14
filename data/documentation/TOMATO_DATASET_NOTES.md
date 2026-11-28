# Tomato Experimental Dataset Documentation

## Research Source

Title: Tackling postharvest tomato losses in tropical climates
using a passive cooling blanket.

Authors: Felicioni et al. (2025)

Journal: Scientia Horticulturae

DOI: 10.1016/j.scienta.2025.114313

Dataset:
https://zenodo.org/records/15856413

Location: Uganda

Crop: Tomato

## Dataset 1: Figure6_data.xlsx

Worksheets:
- Tabelle1
- weight
- firmness
- color
- brix
- ph
- brix ph ratio

Main experimental variables:
- Storage day
- Irrigation treatment
- Cooling blanket condition
- Tomato maturity
- Weight
- Firmness
- Colour
- Brix
- pH

Important limitation:
The main worksheet contains additional empty Excel formatting
columns. Summary tables must not be treated as raw observations.

## Dataset 2: Figure8_heatmap_rev.xlsx

Worksheet:
Figure7_heatmap_cleaned_raw

Variables:
- RH
- Temperature_C
- Ripening_stage
- Storage_time
- Weight_loss
- Firmness_N
- Color
- pH
- SSC
- SSC_acidity

Original rows: 158

Unique environmental conditions: 19

Conditions with valid weight-loss targets: 16

Positive target conditions: 15

Negative target conditions: 1

Missing target conditions: 3

Important limitation:
Repeated rows share the same weight-loss target within an
environmental condition. They must not be treated as independent
weight-loss observations.

## Research Limitations

1. Both datasets represent tomato experiments conducted in Uganda.
2. They do not independently establish generalization across
   Indian crops and agricultural regions.
3. Figure 8 has very few unique target-bearing conditions.
4. Figure 6 and Figure 8 must not be merged without verifying
   experimental correspondence and measurement definitions.
5. Negative and missing target values require investigation.
6. Experimental treatment codes must be verified against the
   research methodology before interpretation.

## Intended Project Use

- Experimental data exploration.
- Understanding environmental and storage-related factors.
- Descriptive analysis of tomato quality changes.
- Supporting the research background and methodology.

These datasets are not yet approved as a combined training
dataset for a general-purpose crop-loss prediction model.

## Figure 6: Additional Data Integrity Findings

An integrity audit of the original weight worksheet identified:

- Day 0 observations: 94
- Day 14 observations: 187
- Negative weight differences: 33
- Zero weight differences: 0
- Missing weight differences: 0

All 33 negative differences are present in the original Excel
workbook and are calculated using its existing formulas.
They have not been introduced by preprocessing.

### Confirmed Formula Pairing Error

Excel row 259 contains a treatment-pairing inconsistency:

- Day 14 treatment: C2
- Referenced Day 0 treatment: C1
- Final weight: 103 g
- Calculated difference: -42 g
- Calculated percentage: -68.85%

The original formula references the wrong treatment group.
The correct initial measurement cannot be established confidently
without sample identifiers.

### Duplicate Observations

Exact duplicate observations are present in both the original
workbook and processed dataset. They have been preserved because
the available data does not establish whether they represent
repeated measurements or accidental duplication.

### Data Handling Decision

- Preserve the original Excel workbook unchanged.
- Do not automatically remove negative differences.
- Do not automatically remove duplicate observations.
- Do not manually correct the mismatched pairing without
  supporting experimental evidence.
- Treat Figure 6 as exploratory experimental data until its
  measurement and pairing limitations are resolved.

Detailed findings: TOMATO_WEIGHT_LOSS_INTEGRITY_AUDIT.md
