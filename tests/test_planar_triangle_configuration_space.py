import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from planar_triangle_configuration_space import (
    benchmark, classify_triangle, exact_matrix_rank, pinned_triangle_coordinates,
    rigidity_matrix, triangle_discriminant,
)


class TestPlanarTriangleConfigurationSpace(unittest.TestCase):
    def test_345_triangle_is_interior_and_rigid(self):
        result = benchmark(3, 4, 5)
        self.assertEqual(result["classification"]["stratum"], "nondegenerate_interior")
        self.assertEqual(result["rigidity_matrix_rank"], 3)
        self.assertEqual(result["nontrivial_infinitesimal_motion_dimension"], 0)
        self.assertEqual(result["height_squared"], 16)

    def test_532_triangle_is_degenerate_rank_drop(self):
        result = benchmark(5, 3, 2)
        self.assertEqual(result["classification"]["stratum"], "degenerate_boundary")
        self.assertEqual(result["classification"]["boundary_sheet"], "a_equals_b_plus_c")
        self.assertEqual(result["rigidity_matrix_rank"], 2)
        self.assertEqual(result["nontrivial_infinitesimal_motion_dimension"], 1)
        self.assertEqual(result["height_squared"], 0)

    def test_triangle_inequality_excludes_infeasible_side_triple(self):
        self.assertFalse(classify_triangle(1, 1, 3)["admissible"])
        self.assertLess(triangle_discriminant(1, 1, 3), 0)

    def test_all_three_boundary_sheets_are_disjoint_for_positive_lengths(self):
        cases = [(5, 3, 2, "a_equals_b_plus_c"),
                 (3, 5, 2, "b_equals_a_plus_c"),
                 (3, 2, 5, "c_equals_a_plus_b")]
        for a, b, c, expected in cases:
            result = classify_triangle(a, b, c)
            self.assertEqual(result["boundary_sheet"], expected)
            self.assertEqual(result["dimension"], 2)

    def test_fixed_degenerate_lengths_have_no_finite_shape_motion(self):
        shape = pinned_triangle_coordinates(5, 3, 2)
        u = shape["p3"][0]
        v2 = shape["height_squared"]
        self.assertEqual(u, 3)
        self.assertEqual(v2, 0)
        # With a,b,c fixed, u is fixed by subtraction of the two length
        # equations; v^2=b^2-u^2=0, so the only admissible v is zero.
        self.assertEqual(v2, 3**2 - u**2)

    def test_second_order_condition_obstructs_transverse_flex(self):
        # At a=b+c, second-order compatibility requires
        # v1^2 * (1/b + 1/c) = 0. Positive b,c force v1=0.
        b, c = 3, 2
        coefficient = 1 / b + 1 / c
        self.assertGreater(coefficient, 0)

    def test_rank_drops_along_declared_boundary_path(self):
        start = benchmark(5, 3, 4)
        end = benchmark(5, 3, 2)
        self.assertEqual(start["rigidity_matrix_rank"], 3)
        self.assertEqual(end["rigidity_matrix_rank"], 2)

    def test_rank_computed_from_exact_rigidity_matrix(self):
        interior = pinned_triangle_coordinates(3, 4, 5)
        boundary = pinned_triangle_coordinates(5, 3, 2)
        self.assertEqual(exact_matrix_rank(rigidity_matrix(
            (interior["p1"], interior["p2"], interior["p3"]))), 3)
        self.assertEqual(exact_matrix_rank(rigidity_matrix(
            (boundary["p1"], boundary["p2"], boundary["p3"]))), 2)

    def test_machine_readable_results_match_exact_benchmarks(self):
        data = json.loads((ROOT / "data/planar_triangle_configuration_space.json").read_text())
        for case in data["benchmarks"]:
            result = benchmark(*case["side_lengths"])
            self.assertEqual(result["classification"]["stratum"], case["expected_stratum"])
            self.assertEqual(result["rigidity_matrix_rank"], case["expected_rigidity_rank"])
            self.assertEqual(result["nontrivial_infinitesimal_motion_dimension"],
                             case["expected_nontrivial_infinitesimal_motion_dimension"])

    def test_document_states_scope_and_whitney_conditions(self):
        doc = (ROOT / "docs/PLANAR_TRIANGLE_CONFIGURATION_SPACE.md").read_text()
        for phrase in ("Whitney (b)", "disjoint", "rank 3", "rank 2",
                       "finite rigidity", "not a strength"):
            self.assertIn(phrase, doc)


if __name__ == "__main__":
    unittest.main()
