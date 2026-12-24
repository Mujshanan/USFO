import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

class ContextConditionedFrameworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.framework = load_json("data/context_conditioned_framework.json")
        cls.example = load_json("examples/context-conditioned-example.json")

    def test_framework_identity_and_status(self):
        self.assertEqual(self.framework["framework_id"], "USFO-CCSGV-001")
        self.assertEqual(self.framework["status"], "proposed-research-framework")

    def test_context_dimensions_are_complete_and_unique(self):
        dimensions = self.framework["context_dimensions"]
        ids = [item["id"] for item in dimensions]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 9)
        self.assertTrue(all(item["symbol"] and item["description"] for item in dimensions))

    def test_pipeline_stages_are_ordered_and_unique(self):
        stages = self.framework["stages"]
        self.assertEqual([x["order"] for x in stages], list(range(len(stages))))
        ids = [x["id"] for x in stages]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(x["outputs"] and x["gate"] for x in stages))

    def test_verification_statuses_are_conservative(self):
        statuses = self.framework["status_semantics"]
        self.assertEqual(set(statuses), {"not_assessed", "rejected", "conditional", "verified"})
        self.assertIn("context", statuses["verified"])
        self.assertIn("independent review", statuses["verified"])

    def test_check_result_vocabulary_is_explicit(self):
        self.assertEqual(set(self.framework["check_result_values"]), {"pass", "fail", "indeterminate", "not_applicable"})
        self.assertGreaterEqual(len(self.framework["verification_check_types"]), 6)

    def test_invariants_and_provenance_are_declared(self):
        self.assertGreaterEqual(len(self.framework["invariants"]), 8)
        self.assertIn("context_revision", self.framework["provenance_node_types"])
        self.assertIn("invalidates", self.framework["provenance_edge_types"])

    def test_hypotheses_are_falsifiable(self):
        hypotheses = self.framework["research_hypotheses"]
        self.assertEqual(len(hypotheses), 5)
        for hypothesis in hypotheses:
            self.assertTrue(hypothesis["claim"])
            self.assertGreaterEqual(len(hypothesis["metrics"]), 2)

    def test_example_does_not_claim_engineering_validation(self):
        self.assertEqual(self.example["status"], "illustrative-not-an-engineering-design")
        self.assertEqual(self.example["expected_status_before_site_and_code_definition"], "conditional")
        self.assertIn("site_environment", self.example["context"])
        self.assertIn("regulation", self.example["context"])

if __name__ == "__main__":
    unittest.main()
