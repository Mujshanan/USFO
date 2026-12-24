import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from c4_global_rank_stratification import (
    classify_c4_placement,
    validate_c4_placement,
)


class TestC4GlobalRankStratification(unittest.TestCase):
    def test_exact_pointwise_ranks_match_two_primary_rank_loci(self):
        cases = [
            ([[0, 0], [1, 0], [1, 1], [0, 1]], 4),
            ([[0, 0], [2, 0], [3, 2], [0, 1]], 4),
            ([[0, 0], [1, 0], [3, 0], [7, 0]], 3),
            ([[0, 0], [3, 0], [1, 0], [7, 0]], 3),
        ]
        for points, expected in cases:
            result = classify_c4_placement(points)
            self.assertEqual(result["rigidity_rank"], expected)
            self.assertEqual(result["self_stress_dimension"], 4 - expected)

    def test_production_validator_rejects_adjacent_coincidence(self):
        points = [[0, 0], [0, 0], [1, 0], [0, 1]]
        with self.assertRaises(ValueError):
            validate_c4_placement(points)
        with self.assertRaises(ValueError):
            classify_c4_placement(points)

    def test_validator_rejects_wrong_vertex_count_and_dimension(self):
        with self.assertRaises(ValueError):
            validate_c4_placement([[0, 0], [1, 0], [1, 1]])
        with self.assertRaises(ValueError):
            validate_c4_placement([[0, 0], [1, 0], [1, 1], [0, 1, 2]])

    def test_validator_returns_exact_rational_coordinates(self):
        result = validate_c4_placement([[0, 0], ["1/3", 0], [1, 1], [0, 1]])
        self.assertEqual(str(result[1][0]), "1/3")

    def test_stratification_claim_is_restricted(self):
        import json
        model = json.loads(
            (ROOT / "data/c4_global_rank_stratification.json").read_text()
        )
        self.assertEqual(
            model["status"],
            "proved-restricted-global-whitney-b-stratification",
        )
        self.assertFalse(model["domain"]["fixed_edge_lengths"])
        self.assertIn("fixed edge-length realization fibers", model["exclusions"])

    def test_rank_formula_and_whitney_scope_are_explicit(self):
        import json
        model = json.loads(
            (ROOT / "data/c4_global_rank_stratification.json").read_text()
        )
        self.assertEqual([s["rigidity_rank"] for s in model["strata"]], [4, 3])
        self.assertIn("Whitney (a) and (b)", model["whitney"]["whitney_a_b"])
        self.assertIn("connected components", model["whitney"]["connected_strata_note"])


if __name__ == "__main__":
    unittest.main()
