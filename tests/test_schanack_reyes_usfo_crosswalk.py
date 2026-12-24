import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class SchanackReyesUSFOCrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/schanack_reyes_2026_usfo_crosswalk.json").read_text())
        cls.taxonomy = json.loads((ROOT / "data/source_taxonomy_schanack_reyes_2026.json").read_text())
        cls.matrix = json.loads((ROOT / "data/form_classification_matrix.json").read_text())

    def test_every_transcribed_family_form_and_variant_is_crosswalked(self):
        expected = {n["source_node_id"] for n in self.taxonomy["nodes"] if n["node_kind"] in {"family", "form", "variant"}}
        actual = {r["source_node_id"] for r in self.data["records"]}
        self.assertEqual(expected, actual)

    def test_source_reported_83_is_not_misrepresented_as_row_count(self):
        self.assertEqual(self.data["source_reported_type_count"], 83)
        self.assertNotEqual(self.data["crosswalked_terms"], 83)
        self.assertIn("does not provide a flat machine-readable", self.data["reconciliation"]["note"])

    def test_statuses_are_controlled_and_counts_reconcile(self):
        allowed = {"exact", "partial", "missing_candidate", "taxonomy_family", "facet_level_variant"}
        for r in self.data["records"]:
            self.assertIn(r["match_status"], allowed)
        for status in allowed:
            self.assertEqual(self.data["reconciliation"][status], sum(r["match_status"] == status for r in self.data["records"]))

    def test_all_mapped_form_ids_resolve(self):
        valid = {r["form_id"] for r in self.matrix["records"]}
        for r in self.data["records"]:
            self.assertTrue(set(r["usfo_form_ids"]).issubset(valid))

    def test_exact_matches_are_limited_to_grounded_equivalences(self):
        exact = {r["source_label_en"] for r in self.data["records"] if r["match_status"] == "exact"}
        self.assertTrue({"Barrel vault", "Hyperbolic paraboloid shell", "Cylindrical shell", "Folded plate", "Tensegrity", "Space truss"}.issubset(exact))

    def test_missing_candidates_include_foundational_forms(self):
        missing = {r["source_label_en"] for r in self.data["records"] if r["match_status"] == "missing_candidate"}
        self.assertTrue({"Column", "Gerber beam", "Slab", "Portal frame", "Mesh", "Curved truss"}.issubset(missing))


if __name__ == "__main__":
    unittest.main()
