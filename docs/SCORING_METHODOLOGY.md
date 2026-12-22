# Baseline Scoring Methodology

## Purpose

This scoring model is a learning prototype for prioritizing review. It is not an industry standard, certification, or universal measure of vendor risk.

## Inputs

Each control has:
- Inherent severity: critical, high, medium, or low
- Response status: implemented, partial, not implemented, or unknown
- Evidence status: provided, missing, or not applicable

## Weights

| Severity | Weight |
|---|---:|
| Critical | 5 |
| High | 4 |
| Medium | 3 |
| Low | 2 |

Response factors:

| Response | Factor |
|---|---:|
| Implemented | 0.00 |
| Partial | 0.50 |
| Not implemented | 1.00 |
| Unknown | 0.75 |

Missing evidence adds 0.20 times the severity weight. This is an evidence-quality penalty, not proof that the control is absent.

For each control:

`control points = severity weight × response factor + severity weight × evidence penalty`

The maximum possible points for a control are `severity weight × 1.20`.

The overall score is the sum of control points divided by the sum of maximum possible points, multiplied by 100.

## Prototype rating bands

- Low: below 30
- Moderate: 30 to below 60
- High: 60 or above

These bands are provisional and must be calibrated against an explicitly defined risk appetite and test dataset before operational use.

## Mandatory human review

Flag a control when its response is partial, not implemented, or unknown, or when supporting evidence is missing.

## Important limitations

The prototype does not yet account for business criticality, data sensitivity, exposure, contract terms, fourth parties, compensating controls, evidence freshness, or independent validation. A human reviewer must consider these factors before making a decision.
