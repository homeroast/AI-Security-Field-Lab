# Project Brief: AI-Assisted Vendor Risk Assessment

## Problem

Initial third-party security assessments often involve repetitive reading, control mapping, evidence tracking, and report drafting. These activities consume analyst time, while inconsistent review practices can make assessments difficult to compare.

## Objective

Build a transparent workflow that helps an analyst organize vendor questionnaire responses, identify potential control gaps and evidence deficiencies, and prepare a reviewable preliminary assessment.

## Intended users

- SMB and mid-market security practitioners
- Vendor risk analysts
- vCISO and security consulting practitioners

## Initial scope

1. Accept a structured vendor questionnaire.
2. Validate required fields and allowed values.
3. Apply explainable baseline rules.
4. Flag incomplete answers and missing evidence.
5. Produce structured findings and an overall preliminary rating.

## Out of scope for the first milestone

- Automated vendor approval or rejection
- Legal or regulatory determinations
- Processing confidential client evidence
- Autonomous access to vendor systems
- Claims of independent verification based solely on questionnaire answers

## Success criteria

- The same input produces the same result.
- Every score component can be explained.
- Missing evidence is distinguished from a failed control.
- Findings include a reason for human review.
- Unit tests cover normal and invalid inputs.
- Limitations are visible in the output and documentation.

## Future AI enhancement

After the baseline is tested, an LLM may help classify narrative answers, extract evidence claims, identify contradictions, and draft explanations. The model must cite the input passages supporting each claim. Unsupported conclusions must be marked as unknown or requiring review.
