import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from physical_truss_equilibrium import evaluate_equilibrium
from vector_aware_continuation import (
    central_joint_force_vectors, classify_joint_continuation, rotate_vectors,
)


class TestVectorAwareContinuation(unittest.TestCase):
    def setUp(self):
        self.vectors = central_joint_force_vectors(evaluate_equilibrium())

    def test_central_joint_has_unique_opposite_force_pairing(self):
        result = classify_joint_continuation(self.vectors)
        self.assertEqual(result["status"], "UNIQUE")
        self.assertEqual(result["pairings"], ((("a", "e"), ("b", "d")),))
        self.assertAlmostEqual(result["total_joint_force"][0], 0.0, places=12)
        self.assertAlmostEqual(result["total_joint_force"][1], 0.0, places=12)

    def test_pairing_is_rotation_covariant(self):
        baseline = classify_joint_continuation(self.vectors)
        rotated = classify_joint_continuation(rotate_vectors(self.vectors, 0.731))
        self.assertEqual(rotated["status"], baseline["status"])
        self.assertEqual(rotated["pairings"], baseline["pairings"])

    def test_three_way_equilibrated_joint_is_unresolved(self):
        root3 = math.sqrt(3.0)
        vectors = {"u": (1.0, 0.0), "v": (-0.5, root3/2),
                   "w": (-0.5, -root3/2)}
        result = classify_joint_continuation(vectors)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["reason"], "odd_incident_member_count")

    def test_balanced_four_way_joint_can_have_no_pairwise_matching(self):
        vectors = {"a": (1.0, 0.0), "b": (0.0, 1.0),
                   "c": (-0.6, -0.8), "d": (-0.4, -0.2)}
        result = classify_joint_continuation(vectors)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["pairings"], ())
        self.assertAlmostEqual(result["total_joint_force"][0], 0.0, places=12)
        self.assertAlmostEqual(result["total_joint_force"][1], 0.0, places=12)

    def test_multiple_pairings_are_reported(self):
        vectors = {"a": (1.0, 0.0), "b": (1.0, 0.0),
                   "c": (-1.0, 0.0), "d": (-1.0, 0.0)}
        result = classify_joint_continuation(vectors)
        self.assertEqual(result["status"], "MULTIPLE")
        self.assertEqual(len(result["pairings"]), 2)

    def test_zero_force_member_is_degenerate(self):
        result = classify_joint_continuation({"a": (0.0, 0.0), "b": (1.0, 0.0)})
        self.assertEqual(result["status"], "DEGENERATE")
        self.assertEqual(result["unpaired"], ("a",))


if __name__ == "__main__":
    unittest.main()
