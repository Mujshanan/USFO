import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from constraint_manifold import assess_constraints
from general_framework_rank_stratification import classify_framework


class TestConstraintManifold(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/k4_flattening_constraint_benchmark.json").read_text()
        )

    def test_regular_equality_system(self):
        result = assess_constraints(
            [1, 2, 3],
            [0],
            [[1, 0, 0]],
        )
        self.assertEqual(result["verdict"], "regular")
        self.assertEqual(result["equality_manifold_dimension"], 2)

    def test_active_inequality_creates_corner_face(self):
        result = assess_constraints(
            [1, 2, 3],
            [0],
            [[1, 0, 0]],
            [0, 1],
            [[0, 1, 0], [0, 0, 1]],
        )
        self.assertEqual(result["verdict"], "regular")
        self.assertEqual(result["equality_manifold_dimension"], 2)
        self.assertEqual(result["corner_codimension"], 1)
        self.assertEqual(result["active_face_dimension"], 1)
        self.assertEqual(result["active_inequalities"], [0])

    def test_inadmissible_equality_and_inequality(self):
        result = assess_constraints(
            [1, 2],
            [1],
            [[1, 0]],
            [-1],
            [[0, 1]],
        )
        self.assertEqual(result["verdict"], "inadmissible")
        self.assertEqual(result["violated_equalities"], [0])
        self.assertEqual(result["violated_inequalities"], [0])

    def test_dependent_constraints_are_unresolved_not_inadmissible(self):
        result = assess_constraints(
            [1, 2],
            [0, 0],
            [[1, 0], [2, 0]],
        )
        self.assertEqual(result["verdict"], "unresolved")
        self.assertTrue(result["admissible"])
        self.assertEqual(result["combined_constraint_rank"], 1)
        self.assertIsNone(result["equality_manifold_dimension"])

    def test_rejects_malformed_jacobians(self):
        with self.assertRaises(ValueError):
            assess_constraints([1, 2], [0], [[1]])
        with self.assertRaises(ValueError):
            assess_constraints([1, 2], [], [], [0], [])

    def test_k4_flattening_rank_and_fibre_interpretation(self):
        graph = self.data["graph"]
        for case in self.data["cases"]:
            result = classify_framework(
                graph["vertices"], graph["edges"], case["points"]
            )
            self.assertEqual(result["rigidity_rank"], case["rigidity_rank"])
            self.assertEqual(
                result["self_stress_dimension"],
                case["self_stress_dimension"],
            )
            self.assertEqual(
                result["infinitesimal_motion_dimension"],
                case["infinitesimal_motion_nullity"],
            )
            self.assertFalse(case["raw_six_equation_full_row_rank"])
        self.assertEqual(self.data["fixed_length_fibre_analysis"][
            "collinear_t_zero"
        ].split(",")[0], "For squared lengths (1")

    def test_k4_claim_boundary_is_explicit(self):
        self.assertIn("not a continuous motion", self.data["claim_boundary"])
        self.assertIn("smooth 3-dimensional", self.data[
            "fixed_length_fibre_analysis"
        ]["key_result"])


if __name__ == "__main__":
    unittest.main()
