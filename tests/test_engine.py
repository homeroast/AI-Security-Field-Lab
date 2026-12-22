import unittest

from src.vendor_risk.engine import assess_vendor


def vendor_with(control):
    return {"vendor_name": "Test Vendor", "controls": [control]}


def control(response="implemented", evidence="provided", severity="high"):
    return {
        "control_id": "TEST-01",
        "domain": "Test",
        "question": "Is the control implemented?",
        "inherent_severity": severity,
        "response_status": response,
        "evidence_status": evidence,
    }


class AssessmentEngineTests(unittest.TestCase):
    def test_implemented_with_evidence_has_zero_points(self):
        result = assess_vendor(vendor_with(control()))
        self.assertEqual(result["findings"][0]["risk_points"], 0.0)
        self.assertEqual(result["risk_rating"], "Low")

    def test_not_implemented_scores_higher_than_partial(self):
        partial = assess_vendor(vendor_with(control(response="partial")))
        missing = assess_vendor(vendor_with(control(response="not_implemented")))
        self.assertGreater(
            missing["findings"][0]["risk_points"],
            partial["findings"][0]["risk_points"],
        )

    def test_missing_evidence_adds_points_and_review_flag(self):
        result = assess_vendor(vendor_with(control(evidence="missing")))
        finding = result["findings"][0]
        self.assertGreater(finding["risk_points"], 0)
        self.assertTrue(finding["review_required"])
        self.assertEqual(finding["response_status"], "implemented")

    def test_unknown_response_requires_review(self):
        result = assess_vendor(vendor_with(control(response="unknown")))
        self.assertTrue(result["findings"][0]["review_required"])

    def test_empty_controls_rejected(self):
        with self.assertRaises(ValueError):
            assess_vendor({"vendor_name": "Empty Vendor", "controls": []})

    def test_invalid_severity_rejected(self):
        with self.assertRaises(ValueError):
            assess_vendor(vendor_with(control(severity="extreme")))


if __name__ == "__main__":
    unittest.main()
