import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestMorseCerfStructuralTransitions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/morse_cerf_structural_transitions.json").read_text()
        )
        cls.doc = (
            ROOT / "docs/MORSE_CERF_STRUCTURAL_TRANSITIONS.md"
        ).read_text()

    def test_three_spaces_are_distinguished(self):
        ids = {item["id"] for item in self.data["spaces"]}
        self.assertEqual(
            ids,
            {"DESIGN-DOMAIN", "REALIZATION-SPACE", "MECHANICAL-STATE-SPACE"},
        )

    def test_all_four_theoretical_frameworks_have_scoped_sources(self):
        theories = {item["id"]: item for item in self.data["theories"]}
        self.assertEqual(
            set(theories),
            {"MORSE", "CERF", "STRATIFIED-MORSE", "LEVEL-SET-OPTIMIZATION"},
        )
        for item in theories.values():
            self.assertTrue(item["source_refs"])
            self.assertTrue(item["conditions"])
            self.assertTrue(item["not_claimed"])

    def test_cerf_normal_form_has_expected_critical_point_counts(self):
        fixture = next(
            x for x in self.data["analytical_fixtures"]
            if x["id"] == "CERF-1D-BIRTH-DEATH"
        )
        self.assertEqual(fixture["critical_equation"], "x^2=lambda")
        self.assertEqual(fixture["cases"][0]["critical_points"], 0)
        self.assertEqual(fixture["cases"][1]["type"], "degenerate")
        self.assertEqual(fixture["cases"][2]["critical_points"], 2)

    def test_morse_disk_fixture_has_non_degenerate_hessian(self):
        fixture = next(
            x for x in self.data["analytical_fixtures"]
            if x["id"] == "MORSE-DISK-NUCLEATION"
        )
        hessian = fixture["hessian"]
        determinant = hessian[0][0] * hessian[1][1] - hessian[0][1] * hessian[1][0]
        self.assertNotEqual(determinant, 0)

    def test_k4_rank_drop_is_not_mislabeled_as_morse_event(self):
        k4 = self.data["k4_interpretation"]
        self.assertEqual(k4["rank_before"], 5)
        self.assertEqual(k4["rank_at_flattening"], 3)
        self.assertIn("not_demonstrated_morse", k4["status"])
        self.assertEqual(k4["fixed_length_fibre_at_flattening"], "R^2 x S^1")

    def test_level_set_hole_nucleation_limitation_is_explicit(self):
        text = self.doc.lower()
        self.assertIn("hole nucleation", text)
        self.assertIn("topological derivatives", text)
        self.assertIn("not automatically imply", text)

    def test_transition_certificate_separates_mechanics(self):
        fields = self.data["transition_certificate_fields"]
        self.assertIn("before_after_topological_invariants", fields)
        self.assertIn("balance_and_constitutive_checks", fields)
        self.assertIn("stability_and_failure_checks", fields)

    def test_all_references_exist_in_literature_registry(self):
        literature = json.loads((ROOT / "data/literature.json").read_text())
        ids = {item["id"] for item in literature["references"]}
        self.assertTrue(set(self.data["references"]).issubset(ids))


if __name__ == "__main__":
    unittest.main()
