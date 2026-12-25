import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from path_identifiability import (
    F, ambiguity_basis, audit_finite_transformation, identifies_admissible_set,
    linear_observation, matrix, merge_split_benchmark,
    minimum_cost_measurement_basis, rank, restricted_measurement_matrix,
)


class TestMergeSplitIdentifiability(unittest.TestCase):
    def setUp(self):
        self.model = merge_split_benchmark()
        self.M = self.model["transfer_matrix"]
        self.D = self.model["admissible"]
        self.W = ambiguity_basis(self.D, self.M)

    def test_merge_split_has_one_dimensional_ambiguity(self):
        self.assertEqual(rank(self.M), 3)
        self.assertEqual(len(self.W), 1)
        expected = self.model["ambiguity_direction"]
        actual = self.W[0]
        self.assertTrue(actual == expected or actual == [-x for x in expected])
        for x in self.D:
            self.assertEqual(linear_observation(self.M, x),
                             [Fraction(1)] * 8)

    def test_all_edge_and_cut_observations_fail_to_resolve_pairing(self):
        # Each edge-flow row, and every linear combination of such rows,
        # factors through the existing transfer map M.
        edge_rows = [row[:] for row in self.M]
        self.assertFalse(identifies_admissible_set(edge_rows, self.W))
        restricted = restricted_measurement_matrix(edge_rows, self.W)
        self.assertTrue(all(value == 0 for row in restricted for value in row))

        # The cut S={s} has two crossing edges: s-a and s-b.
        # Its resultant is their sum, [1, 1, 1, 1].
        cut_row = [1, 1, 1, 1]
        self.assertFalse(identifies_admissible_set(edge_rows + [cut_row], self.W))

    def test_path_coordinate_is_algebraically_sufficient_but_not_physical_proof(self):
        path_coordinate_x1 = [[1, 0, 0, 0]]
        self.assertTrue(identifies_admissible_set(path_coordinate_x1, self.W))
        self.assertEqual(rank(restricted_measurement_matrix(
            path_coordinate_x1, self.W)), 1)
        # This test establishes algebraic sufficiency only. It makes no claim
        # that a path-weight coordinate is independently measurable in a structure.

    def test_minimum_cost_candidate_selection(self):
        candidates = [
            [1, 0, 0, 0],  # x1
            [0, 1, 0, 0],  # x2
            [0, 0, 1, 0],  # x3
            [0, 0, 0, 1],  # x4
        ]
        result = minimum_cost_measurement_basis(
            candidates, [5, 2, 3, 4], self.W
        )
        self.assertTrue(result["complete"])
        self.assertEqual(result["rank"], 1)
        self.assertEqual(result["indices"], [1])
        self.assertEqual(result["cost"], F(2))

    def test_restricted_library_can_be_insufficient(self):
        # Physical library restricted to existing edge-transfer channels.
        result = minimum_cost_measurement_basis(
            self.M, [1] * len(self.M), self.W
        )
        self.assertFalse(result["complete"])
        self.assertEqual(result["rank"], 0)
        self.assertEqual(result["indices"], [])


class TestTransformationInducedInformationLoss(unittest.TestCase):
    def test_projection_loses_identifiability_despite_commuting_diagram(self):
        source = [[0, 0], [0, 1], [1, 0], [1, 1]]
        target = [[0], [1]]
        identity_source = [[1, 0], [0, 1]]
        identity_target = [[1]]
        projection = [[1, 0]]
        result = audit_finite_transformation(
            source, target, identity_source, identity_target,
            projection, projection
        )
        self.assertTrue(result["commuting"])
        self.assertTrue(result["target_coverage"])
        self.assertFalse(result["ensemble_map_injective"])
        self.assertFalse(result["equivalence_preserved_on_finite_sample"])
        self.assertEqual(result["distinct_target_images"], 2)

    def test_bijective_coordinate_swap_preserves_equivalence(self):
        source = [[0, 0], [0, 1], [1, 0], [1, 1]]
        target = [[0, 0], [0, 1], [1, 0], [1, 1]]
        identity = [[1, 0], [0, 1]]
        swap = [[0, 1], [1, 0]]
        result = audit_finite_transformation(
            source, target, identity, identity, swap, swap
        )
        self.assertTrue(result["commuting"])
        self.assertTrue(result["target_coverage"])
        self.assertTrue(result["ensemble_map_injective"])
        self.assertTrue(result["equivalence_preserved_on_finite_sample"])


if __name__ == "__main__":
    unittest.main()
