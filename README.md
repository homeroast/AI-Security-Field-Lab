# AI-Security-Field-Lab

A practical portfolio lab for building, evaluating, and governing AI-enabled security workflows.

## First project: Vendor Risk Assessment Engine

This first milestone is a deliberately small, explainable baseline. It accepts a synthetic vendor questionnaire, applies transparent deterministic rules, and produces a preliminary risk assessment with human-review flags.

**It does not use an LLM yet.** We will establish a reliable baseline first, then add AI-assisted evidence interpretation and compare its output against the baseline. This makes the project more defensible and gives us something measurable to evaluate.

## Current status

- [x] Initial repository structure
- [x] Synthetic vendor questionnaire
- [x] Explainable baseline scoring engine
- [x] Unit tests
- [ ] Evidence-quality analysis
- [ ] AI-assisted analysis
- [ ] Evaluation dataset and error analysis
- [ ] Human-review workflow
- [ ] Management report

## Quick start

Requires Python 3.10 or newer. No third-party packages are required for the baseline.

```bash
python -m src.vendor_risk.engine data/sample_vendor.json
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Repository layout

```text
AI-Security-Field-Lab/
├── data/
│   └── sample_vendor.json
├── docs/
│   ├── EVALUATION_PLAN.md
│   ├── PROJECT_BRIEF.md
│   ├── SCORING_METHODOLOGY.md
│   └── LEARNING_LOG.md
├── schemas/
│   └── vendor_questionnaire.schema.json
├── src/
│   └── vendor_risk/
│       ├── __init__.py
│       └── engine.py
├── tests/
│   └── test_engine.py
├── .gitignore
└── README.md
```

## Safety and scope

- Use synthetic, public, or explicitly authorized information only.
- Do not upload employer or client questionnaires, contracts, audit reports, or confidential evidence to public AI services.
- Treat every generated result as a preliminary assessment, not a vendor approval decision.
- Preserve source references and require a human reviewer to validate findings.
- Never interpret a missing answer as proof that a control is absent; record it as an evidence or information gap.

## Learning approach

Build a small working capability, test it, document what it gets wrong, and improve it. The goal is not to automate judgment away. The goal is to make routine analysis more consistent while keeping consequential decisions reviewable.
