# Evaluation Plan

## What we are evaluating

The deterministic baseline is evaluated for correctness and consistency before AI is introduced. Later, AI-assisted extraction and interpretation will be evaluated separately.

## Baseline tests

- Valid implemented control with evidence produces zero risk points.
- Not-implemented control produces more points than a partial control of the same severity.
- Missing evidence increases points but does not change the response status.
- Unknown response triggers human review.
- Invalid severity or status is rejected.
- Empty control lists are rejected.

## AI evaluation (future)

Create a small labeled set of synthetic questionnaire answers and evidence excerpts. For each item, record:
- Expected control classification
- Supporting source passage
- Whether evidence is sufficient
- Expected uncertainty / review flag
- Severity and rationale

Measure:
- Classification accuracy
- Unsupported-claim rate
- Evidence citation accuracy
- False-negative rate for material gaps
- Human correction rate
- Time required for analyst review

Do not optimize only for speed. A faster workflow that misses material risks is not an improvement.

## Acceptance principle

The AI component should be used only when it demonstrates measurable improvement over the baseline without unacceptable increases in unsupported claims or missed risks.
