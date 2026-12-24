import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TestStratifiedStructuralFormSpace(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/stratified_structural_form_space.json").read_text())
        cls.doc = (ROOT / "docs/STRATIFIED_STRUCTURAL_FORM_SPACE.md").read_text()

    def test_proposal_status_and_claim_boundary(self):
        self.assertEqual(self.data["model_id"], "USFO-STRATIFIED-SPACE-001")
        self.assertEqual(self.data["status"], "proposed-research-formalization")
        self.assertIn("Not an established universal theory", self.data["claim_boundary"])

    def test_axioms_unique_and_complete(self):
        ids = [a["id"] for a in self.data["axioms"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), {f"A{i}" for i in range(1, 13)})

    def test_preservation_levels_ordered(self):
        self.assertEqual([x["id"] for x in self.data["preservation_levels"]],
                         [f"MP-{i}" for i in range(5)])

    def test_examples_do_not_assume_mechanical_equivalence(self):
        for item in self.data["examples"]:
            self.assertIn(item["default_preservation"], {f"MP-{i}" for i in range(5)})
        self.assertTrue(all(x["default_preservation"] == "MP-0"
                            for x in self.data["examples"][:5]))

    def test_connectivity_is_restricted(self):
        self.assertIn("No universal connectedness",
                      self.data["graph_semantics"]["connectivity_claim"])
        self.assertIn("validity_domain", self.data["graph_semantics"]["edge_fields"])

    def test_proof_obligations_include_mechanics_and_provenance(self):
        required = {"equilibrium_compatibility", "constitutive_energy_work_correspondence",
                    "stability_failure_comparison", "provenance", "independent_verification"}
        self.assertTrue(required.issubset(set(self.data["proof_obligations"])))

    def test_document_covers_core_claims(self):
        for phrase in ("Axioms", "Mechanical meaning", "Are strata connected?",
                       "MP-4", "not an established universal theory"):
            self.assertIn(phrase, self.doc)

if __name__ == "__main__":
    unittest.main()
