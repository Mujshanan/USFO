import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestLiteratureToAxiomAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/literature_to_axiom_audit.json").read_text())
        cls.doc = (ROOT / "docs/LITERATURE_TO_AXIOM_AUDIT.md").read_text()

    def test_audit_covers_all_twelve_axioms_once(self):
        ids = [item["id"] for item in self.data["axioms"]]
        self.assertEqual(len(ids), 12)
        self.assertEqual(set(ids), {f"A{i}" for i in range(1, 13)})

    def test_each_axiom_has_a_verdict_and_actionable_refinement(self):
        allowed = set(self.data["verdict_legend"])
        for item in self.data["axioms"]:
            self.assertIn(item["verdict"], allowed)
            self.assertTrue(item["direct_foundations"])
            self.assertTrue(item["limitation"])
            self.assertTrue(item["required_refinement"])
            self.assertTrue(item["proof_or_test"])

    def test_sources_are_unique_and_referenced(self):
        source_ids = [item["id"] for item in self.data["sources"]]
        self.assertEqual(len(source_ids), len(set(source_ids)))
        known = set(source_ids)
        for item in self.data["axioms"]:
            self.assertTrue(set(item["direct_foundations"]).issubset(known))

    def test_major_stratification_conflict_is_explicit(self):
        findings = {item["id"]: item for item in self.data["critical_findings"]}
        self.assertIn("earlier draft", findings["CF-01"]["finding"])
        self.assertIn("disjoint", findings["CF-01"]["required_resolution"])

    def test_claim_boundary_is_not_universal_theory(self):
        conclusion = self.data["overall_assessment"]["central_conclusion"]
        self.assertIn("does not establish", conclusion)
        self.assertIn("earlier overlap defect has been repaired", conclusion)

    def test_document_covers_all_axioms_and_critical_findings(self):
        for token in [*(f"A{i}" for i in range(1, 13)), "CF-01", "CF-05",
                      "Whitney", "MP-3", "uncertainty"]:
            self.assertIn(token, self.doc)


if __name__ == "__main__":
    unittest.main()
