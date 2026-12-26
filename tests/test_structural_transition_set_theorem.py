import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class TestStructuralTransitionSetSchema(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "data" / "structural_transition_set_theorem.json").open(
            encoding="utf-8"
        ) as stream:
            cls.data = json.load(stream)

    def test_transition_components_are_separate(self):
        components = {item["id"] for item in self.data["transition_components"]}
        self.assertEqual(
            components, {"top", "equilibrium", "stability", "active_set", "failure"}
        )
        self.assertIn("Delta_top", self.data["combined"])
        self.assertIn("Delta_eq", self.data["combined"])
        self.assertIn("Delta_stab0", self.data["combined"])

    def test_hardt_boundary_is_not_the_intrinsic_transition_locus(self):
        partition = self.data["partition"]
        self.assertFalse(partition["canonical"])
        self.assertFalse(partition["minimal"])
        self.assertIn("conservative upper bound", partition["delta_top"])
        top = next(item for item in self.data["transition_components"] if item["id"] == "top")
        self.assertIn("conservative", top["meaning"])

    def test_zero_eigenvalue_is_candidate_not_automatic_transition(self):
        stability = next(
            item for item in self.data["transition_components"]
            if item["id"] == "stability"
        )
        self.assertIn("spectrum(K_t)", stability["definition"])
        self.assertIn("candidate", stability["meaning"])

    def test_claim_boundaries_remain_explicit(self):
        exclusions = self.data["exclusions"]
        self.assertIn("global single-valued equilibrium branch", exclusions)
        self.assertIn("MP-3 response equivalence", exclusions)
        self.assertIn("structural safety", exclusions)

    def test_theorem_requires_declared_semialgebraic_model(self):
        assumptions = " ".join(self.data["assumptions"])
        self.assertIn("semialgebraic", assumptions)
        self.assertIn("continuous symmetric tangent operator", assumptions)
        self.assertIn("all claimed event types explicitly included", assumptions)

    def test_benchmarks_distinguish_geometry_and_mechanics(self):
        benchmarks = self.data["benchmark_sequence"]
        self.assertIn("fixed_length_planar_C4", benchmarks)
        self.assertIn("shallow_arch_load_continuation", benchmarks)
        self.assertIn("cable_truss_slackening", benchmarks)


if __name__ == "__main__":
    unittest.main()
