import json
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from general_framework_rank_stratification import (
    classify_framework, exact_matrix_rank, rigidity_matrix, validate_framework,
)


class TestGeneralFrameworkRankStratification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/general_framework_rank_stratification.json").read_text()
        )
        cls.graphs = {item["id"]: item for item in cls.data["graph_types"]}

    def test_all_exact_pointwise_cases(self):
        for case in self.data["pointwise_cases"]:
            graph = self.graphs[case["graph_id"]]
            result = classify_framework(
                graph["vertices"], graph["edges"], case["points"]
            )
            self.assertEqual(result["rigidity_rank"], case["expected_rank"], case["id"])
            self.assertEqual(
                result["self_stress_dimension"],
                len(graph["edges"]) - case["expected_rank"],
            )
            self.assertEqual(
                result["infinitesimal_motion_dimension"],
                graph["vertices"] * graph["dimension"] - case["expected_rank"],
            )

    def test_k4_rank_drops_at_collinear_placement(self):
        ranks = {}
        for case in self.data["pointwise_cases"]:
            if case["graph_id"] == "K4-2D":
                ranks[case["id"]] = case["expected_rank"]
        self.assertEqual(ranks["K4-2D-GENERIC-SAMPLE"], 5)
        self.assertEqual(ranks["K4-2D-COLLINEAR"], 3)

    def test_c4_rank_drops_at_collinear_placement(self):
        ranks = {
            case["id"]: case["expected_rank"]
            for case in self.data["pointwise_cases"]
            if case["graph_id"] == "C4-2D"
        }
        self.assertEqual(ranks["C4-2D-SQUARE"], 4)
        self.assertEqual(ranks["C4-2D-COLLINEAR"], 3)

    def test_k2_coincident_vertices_have_zero_rank(self):
        case = next(x for x in self.data["pointwise_cases"]
                    if x["id"] == "K2-2D-COINCIDENT")
        graph = self.graphs[case["graph_id"]]
        result = classify_framework(graph["vertices"], graph["edges"], case["points"])
        self.assertEqual(result["rigidity_rank"], 0)
        self.assertEqual(result["self_stress_dimension"], 1)

    def test_fractional_coordinates_are_exact(self):
        matrix = rigidity_matrix(2, [[0, 1]], [[0, 0], ["1/3", "2/3"]])
        self.assertEqual(exact_matrix_rank(matrix), 1)
        self.assertEqual(matrix[0][0], Fraction(-1, 3))

    def test_empty_edge_graph_has_zero_rank(self):
        result = classify_framework(2, [], [[0, 0], [1, 1]])
        self.assertEqual(result["rigidity_rank"], 0)
        self.assertEqual(result["self_stress_dimension"], 0)
        self.assertEqual(result["infinitesimal_motion_dimension"], 4)

    def test_rejects_loops_duplicate_edges_and_bad_points(self):
        with self.assertRaises(ValueError):
            validate_framework(2, [[0, 0]], [[0, 0], [1, 0]])
        with self.assertRaises(ValueError):
            validate_framework(2, [[0, 1], [1, 0]], [[0, 0], [1, 0]])
        with self.assertRaises(ValueError):
            validate_framework(2, [[0, 1]], [[0, 0]])

    def test_rank_layer_definition_and_scope_are_explicit(self):
        model = self.data["mathematical_model"]
        self.assertIn("semialgebraic", model["algebraic_status"])
        self.assertIn("not assumed smooth", model["algebraic_status"])
        self.assertIn("unbounded", self.data["global_construction"]["unbounded_graph_types"])

    def test_whitney_refinement_is_not_claimed_as_computed(self):
        doc = (ROOT / "docs/GENERAL_FRAMEWORK_RANK_STRATIFICATION.md").read_text()
        self.assertIn("does **not** compute a full Whitney stratification", doc)
        self.assertIn("refine these rank layers", doc)
        self.assertIn("tensegrity", doc.lower())


if __name__ == "__main__":
    unittest.main()
