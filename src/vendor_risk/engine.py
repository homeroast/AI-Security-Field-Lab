"""Explainable baseline vendor risk assessment engine.

This first version is intentionally deterministic. AI-assisted analysis will be
added only after we have a testable baseline and evaluation criteria.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


SEVERITY_WEIGHTS = {
    "critical": 5,
    "high": 4,
    "medium": 3,
    "low": 2,
}

RESPONSE_FACTORS = {
    "implemented": 0.0,
    "partial": 0.5,
    "not_implemented": 1.0,
    "unknown": 0.75,
}

EVIDENCE_PENALTY = {
    "provided": 0.0,
    "missing": 0.2,
    "not_applicable": 0.0,
}

REVIEW_STATUSES = {"partial", "not_implemented", "unknown"}


def assess_vendor(vendor: dict[str, Any]) -> dict[str, Any]:
    """Return a preliminary, explainable risk assessment for a vendor record."""
    controls = vendor.get("controls", [])
    if not controls:
        raise ValueError("Vendor record must contain at least one control.")

    findings: list[dict[str, Any]] = []
    weighted_risk = 0.0
    maximum_risk = 0.0

    for control in controls:
        control_id = control["control_id"]
        severity = control["inherent_severity"].lower()
        response = control["response_status"].lower()
        evidence = control["evidence_status"].lower()

        if severity not in SEVERITY_WEIGHTS:
            raise ValueError(f"{control_id}: unsupported severity '{severity}'.")
        if response not in RESPONSE_FACTORS:
            raise ValueError(f"{control_id}: unsupported response '{response}'.")
        if evidence not in EVIDENCE_PENALTY:
            raise ValueError(f"{control_id}: unsupported evidence status '{evidence}'.")

        weight = SEVERITY_WEIGHTS[severity]
        response_component = weight * RESPONSE_FACTORS[response]
        evidence_component = weight * EVIDENCE_PENALTY[evidence]
        control_risk = response_component + evidence_component
        control_maximum = weight * 1.2

        review_reasons = []
        if response in REVIEW_STATUSES:
            review_reasons.append(f"Response requires review: {response}")
        if evidence == "missing":
            review_reasons.append("Supporting evidence is missing")

        if response == "not_implemented":
            disposition = "Potential control gap"
        elif response == "unknown":
            disposition = "Insufficient information"
        elif response == "partial":
            disposition = "Partially implemented; validate scope"
        elif evidence == "missing":
            disposition = "Claim reported; evidence not supplied"
        else:
            disposition = "No issue identified by baseline rules"

        findings.append({
            "control_id": control_id,
            "domain": control["domain"],
            "question": control["question"],
            "inherent_severity": severity,
            "response_status": response,
            "evidence_status": evidence,
            "risk_points": round(control_risk, 2),
            "maximum_points": round(control_maximum, 2),
            "disposition": disposition,
            "review_required": bool(review_reasons),
            "review_reasons": review_reasons,
            "vendor_notes": control.get("notes", ""),
        })

        weighted_risk += control_risk
        maximum_risk += control_maximum

    score = round((weighted_risk / maximum_risk) * 100, 1) if maximum_risk else 0.0

    if score >= 60:
        overall_rating = "High"
    elif score >= 30:
        overall_rating = "Moderate"
    else:
        overall_rating = "Low"

    return {
        "vendor": vendor["vendor_name"],
        "assessment_type": "Preliminary baseline assessment",
        "method": "Transparent deterministic rules; no AI model used",
        "risk_score": score,
        "risk_rating": overall_rating,
        "controls_assessed": len(controls),
        "controls_requiring_review": sum(1 for item in findings if item["review_required"]),
        "findings": findings,
        "limitations": [
            "A questionnaire response is a vendor claim, not independent verification.",
            "A missing answer or document is an information gap, not proof of control failure.",
            "The score is a prioritization aid, not a universal measure of vendor risk.",
            "Business criticality, data sensitivity, contract terms, and compensating controls are not yet modeled.",
            "A qualified human reviewer must validate findings and make any risk acceptance decision.",
        ],
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python -m src.vendor_risk.engine <vendor_json_path>")
        return 2

    input_path = Path(sys.argv[1])
    try:
        vendor = json.loads(input_path.read_text(encoding="utf-8"))
        result = assess_vendor(vendor)
    except (OSError, json.JSONDecodeError, KeyError, ValueError) as exc:
        print(f"Assessment failed: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
