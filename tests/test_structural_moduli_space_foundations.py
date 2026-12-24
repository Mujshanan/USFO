import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestStructuralModuliSpaceFoundations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/structural_moduli_space_foundations.json").read_text()
        )
        cls.doc = (
            ROOT / "docs/STRUCTURAL_MODULI_SPACE_FOUNDATIONS.md"
        ).read_text()

    def test_claim_boundary_rejects_universal_manifold_claim(self):
        self.assertIn("No universal finite-dimensional smooth manifold",
                      self.data["claim_boundary"])
        self.assertIn("not a proof", self.doc.lower())

    def test_conditional_proposition_has_finite_semialgebraic_hypotheses(self):
        proposition = self.data["conditional_proposition"]
        self.assertEqual(len(proposition["assumptions"]), 3)
        self.assertIn("finite", proposition["assumptions"][0])
        self.assertIn("semialgebraic", proposition["assumptions"][1])
        self.assertIn("Whitney (b)", proposition["conclusion"])
        self.assertTrue(proposition["limitations"])

    def test_context_triviality_is_not_mechanical_equivalence(self):
        projection = self.data["context_projection"]
        self.assertIn("homeomorphic", projection["means"])
        self.assertIn("mechanical response equivalence",
                      projection["does_not_mean"])

    def test_continuum_models_are_separate(self):
        self.assertIn("separate infinite-dimensional",
                      self.data["scope"]["continuum_models"])

    def test_primary_strata_are_disjoint(self):
        self.assertTrue(self.data["construction"]["primary_strata_disjoint"])

    def test_mechanical_claim_requires_domain_metric_and_tolerance(self):
        required = set(self.data["mechanical_preservation"]["required_fields"])
        self.assertTrue(any("domain" in x for x in required))
        self.assertTrue(any("metric" in x for x in required))
        self.assertTrue(any("tolerance" in x for x in required))

    def test_category_and_groupoid_claims_are_guarded(self):
        algebra = self.data["transformation_algebra"]
        self.assertIn("composition is associative",
                      algebra["category_allowed_only_if"])
        self.assertIn("invertible", algebra["groupoid_allowed_only_if"])

    def test_sources_are_unique_and_claim_scoped(self):
        sources = self.data["source_registry"]
        ids = [item["id"] for item in sources]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(item["supports"] for item in sources))

    def test_document_covers_core_theorems_and_limitations(self):
        for token in [
            "Whitney (b)", "Hardt", "semialgebraic",
            "regular level-set", "not a diffeomorphism",
            "mechanical equivalence", "infinite-dimensional",
            "Universal Structural Moduli Space"
        ]:
            self.assertIn(token.lower(), self.doc.lower())


if __name__ == "__main__":
    unittest.main()
