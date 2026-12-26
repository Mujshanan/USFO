import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CollapsedStructuralVerificationTests(unittest.TestCase):
    def test_registry_has_one_core_model_and_separate_event_types(self):
        data = json.loads((ROOT / "data/structural_realization_verification.json").read_text())
        self.assertEqual(data["model_id"], "USFO-CDSRV-001")
        ids = {item["id"] for item in data["event_sets"]}
        self.assertEqual(ids, {"topology", "equilibrium", "stability_candidate", "active", "limit_state"})
        self.assertIn("Hardt partition boundaries are conservative", data["event_sets"][0]["qualification"])

    def test_transformation_contract_is_property_typed(self):
        data = json.loads((ROOT / "data/structural_realization_verification.json").read_text())
        contract = data["transformation_contract"]
        self.assertIn("P_src", contract["obligation"])
        self.assertIn("same-property", contract["composition"])
        self.assertIn("no promotion", contract["non_escalation"])

    def test_novelty_is_not_overclaimed(self):
        data = json.loads((ROOT / "data/structural_realization_verification.json").read_text())
        verdict = data["novelty_verdict"]
        self.assertEqual(verdict["broad_universal_structural_theory"], "not_established")
        self.assertEqual(verdict["status"], "research_target_not_yet_proven_novel")

    def test_modal_potential_not_primary_c4_evidence(self):
        data = json.loads((ROOT / "data/structural_realization_verification.json").read_text())
        self.assertIn("independent_modal_potential_is_not_a_C4_mechanical_model",
                      data["excluded_primary_evidence"])


if __name__ == "__main__":
    unittest.main()
