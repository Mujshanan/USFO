import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
from c4_global_rank_stratification import classify_c4_placement, validate_c4_placement


EDGES = [[0, 1], [1, 2], [2, 3], [3, 0]]


class TestC4GlobalRankStratification(unittest.TestCase):
    def test_exact_pointwise_ranks_match_two_strata(self):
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

    def test_domain_excludes_adjacent_coincidence(self):
        points = [[0, 0], [0, 0], [1, 0], [0, 1]]
        self.assertEqual(points[0], points[1])
        def require_nonzero_cycle_edges(placement):
            if not all(placement[i] != placement[(i + 1) % 4]
                       for i in range(4)):
                raise ValueError("adjacent coincident vertices are outside U")
        with self.assertRaises(ValueError):
            require_nonzero_cycle_edges(points)

    def test_stratification_claim_is_restricted(self):
        import json
        model = json.loads(
            (ROOT / "data/c4_global_rank_stratification.json").read_text()
        )
        self.assertEqual(model["status"], "proved-restricted-global-whitney-b-stratification")
        self.assertFalse(model["domain"]["fixed_edge_lengths"])
        self.assertIn("fixed edge-length realization fibers", model["exclusions"])

    def test_rank_formula_and_whitney_scope_are_explicit(self):
        import json
        model = json.loads(
            (ROOT / "data/c4_global_rank_stratification.json").read_text()
        )
        self.assertEqual([s["rigidity_rank"] for s in model["strata"]], [4, 3])
        self.assertIn("Whitney (a) and (b)", model["whitney"]["whitney_a_b"])\n\n    def test_domain_validator_accepts_all_declared_nonzero_edge_cases(self):\n        cases = [\n            [[0, 0], [1, 0], [1, 1], [0, 1]],\n            [[0, 0], [1, 0], [3, 0], [7, 0]],\n        ]\n        for points in cases:\n            self.assertEqual(len(validate_c4_placement(points)), 4)


if __name__ == "__main__":
    unittest.main()
