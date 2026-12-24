import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestCertifiedRadiusFormalization(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/certified_radius_formalization.json").read_text()
        )
        cls.doc = (
            ROOT / "docs/CERTIFIED_RADIUS_FORMALIZATION.md"
        ).read_text()

    def test_status_does_not_claim_lean_verification(self):
        self.assertEqual(self.data["status"], "formalization-specification")
        self.assertTrue(self.data["lean_source_present"])
        self.assertFalse(self.data["lean_build_verified"])
        self.assertTrue(self.data["toolchain_pinned"])

    def test_corrected_core_is_separate_from_verbatim_submission(self):
        submitted = (ROOT / "formal/CertifiedRadius/Submitted.lean").read_text()
        corrected = (ROOT / "formal/CertifiedRadius/CorrectedCore.lean").read_text()
        self.assertIn("simpAlpha_monotone_unit", submitted)
        self.assertIn("simpAlpha_monotone_nonneg", corrected)
        self.assertIn("sharp_transfer_triangle", corrected)
        self.assertIn("radius_budget_mono", corrected)
        self.assertIn("bisectHalf_ordered", corrected)
        self.assertIn("bisectHalf_width", corrected)
        self.assertEqual(self.data["corrected_core_status"], "added_not_compiled")
        self.assertTrue((ROOT / "lean-toolchain").exists())
        self.assertTrue((ROOT / "lakefile.lean").exists())
        self.assertTrue((ROOT / ".github/workflows/lean-certified-radius.yml").exists())

    def test_required_domain_corrections_are_recorded(self):
        claims = {x["id"]: x for x in self.data["claims"]}
        self.assertEqual(claims["CR-01"]["status"], "corrected_core_added_uncompiled")
        self.assertIn("0 ≤ s₁", claims["CR-01"]["premises"])
        self.assertEqual(claims["CR-02"]["status"], "corrected_core_added_uncompiled")

    def test_root_existence_and_width_contraction_are_open(self):
        claims = {x["id"]: x for x in self.data["claims"]}
        self.assertEqual(claims["CR-07"]["status"], "required_not_yet_integrated")
        self.assertEqual(claims["CR-08"]["status"], "required_not_yet_integrated")

    def test_error_budget_is_not_assumed_as_its_own_premise(self):
        claims = {x["id"]: x for x in self.data["claims"]}
        self.assertEqual(claims["CR-09"]["status"], "corrected_triangle_decomposition_added_uncompiled")
        self.assertIn("triangle inequality", self.doc.lower())

    def test_novelty_is_not_overclaimed(self):
        novelty = self.data["novelty_assessment"]
        self.assertFalse(novelty["novelty_established"])
        self.assertIn("bisection root finding", novelty["not_novel_components"])
        self.assertIn("STABILEO-01", self.data["references"])
        self.assertIn("monotone residual root finding by bisection", novelty["direct_comparator"]["overlap"])
        self.assertEqual(novelty["status"], "low_unestablished_after_exact_source_audit")

    def test_source_audit_records_false_and_unproved_claims(self):
        claims = {x["id"]: x for x in self.data["claim_audit"]}
        self.assertEqual(claims["SA-01"]["status"], "false_as_stated")
        self.assertEqual(claims["SA-02"]["status"], "false_as_stated")
        self.assertEqual(claims["SA-06"]["status"], "decision_soundness_not_proved")
        self.assertEqual(self.data["source_status"], "audited_not_compiled")

    def test_validation_gates_are_explicit(self):
        self.assertGreaterEqual(len(self.data["validation_gates"]), 6)
        self.assertIn("sorry", self.doc)
        self.assertIn("physical validity", self.doc.lower())

    def test_right_dini_submission_is_preserved_and_audited(self):
        submitted = (ROOT / "formal/CertifiedRadius/SubmittedRightDini.lean").read_text()
        audit = (ROOT / "docs/CERTIFIED_RADIUS_RIGHT_DINI_AUDIT.md").read_text()
        self.assertIn("le_gronwallBound_of_liminf_deriv_right_le", submitted)
        self.assertIn("comparison_right", submitted)
        self.assertIn("simpAlpha_monotone_unit", submitted)
        self.assertIn("not yet been compiled", audit)
        self.assertIn("SIMP monotonicity remains false", audit)
        self.assertIn("DriftCertificate.sharp_drift_bound", audit)
        self.assertIn("certifiedMargin", audit)


if __name__ == "__main__":
    unittest.main()
