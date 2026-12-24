import math
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
from fixed_length_c4_linkage import (
    classify_fixed_length_placement, intersection_state,
    noncollinear_sample, squared_cycle_lengths,
)


class TestFixedLengthC4Linkage(unittest.TestCase):
    def test_toggle_satisfies_all_fixed_lengths_exactly(self):
        points = [(0, 0), (4, 0), (1, 0), (-2, 0)]
        self.assertEqual(squared_cycle_lengths(points),
                         [Fraction(16), Fraction(9), Fraction(9), Fraction(4)])

    def test_toggle_is_unique_collinear_configuration_rank_three(self):
        result = classify_fixed_length_placement([(0, 0), (4, 0), (1, 0), (-2, 0)])
        self.assertEqual(result["rigidity_rank"], 3)
        self.assertEqual(result["self_stress_dimension"], 1)

    def test_exact_circle_intersection_discriminant(self):
        self.assertEqual(intersection_state(0, 2)["state"], "two_configurations")
        self.assertEqual(intersection_state(0, 2)["height_squared"], Fraction(4))
        self.assertEqual(intersection_state(-2, 0)["state"], "one_tangent_configuration")
        self.assertEqual(intersection_state(-2, 0)["height_squared"], Fraction(0))

    def test_rejects_points_off_fixed_radius_circle(self):
        with self.assertRaises(ValueError):
            intersection_state(0, 1)

    def test_rejects_wrong_fixed_edge_lengths(self):
        with self.assertRaises(ValueError):
            classify_fixed_length_placement([(0, 0), (4, 0), (1, 0), (-1, 0)])

    def test_noncollinear_algebraic_sample_is_on_linkage_and_rank_four(self):
        points = noncollinear_sample()
        squared = []
        for i in range(4):
            dx = points[i][0] - points[(i + 1) % 4][0]
            dy = points[i][1] - points[(i + 1) % 4][1]
            squared.append(dx * dx + dy * dy)
        for got, expected in zip(squared, (16, 9, 9, 4)):
            self.assertTrue(math.isclose(got, expected, rel_tol=1e-12, abs_tol=1e-12))
        from general_framework_rank_stratification import classify_framework
        result = classify_framework(4, [[0, 1], [1, 2], [2, 3], [3, 0]], points)
        self.assertEqual(result["rigidity_rank"], 4)


if __name__ == "__main__":
    unittest.main()
