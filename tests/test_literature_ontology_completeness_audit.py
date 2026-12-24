import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class LiteratureOntologyCompletenessAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads((ROOT / "data/literature_ontology_completeness_audit.json").read_text())
        cls.matrix = json.loads((ROOT / "data/form_classification_matrix.json").read_text())
        cls.literature = json.loads((ROOT / "data/literature.json").read_text())

    def test_baseline_matches_repository_records(self):
        self.assertEqual(self.audit["baseline"]["form_matrix_records"], len(self.matrix["records"]))
        self.assertEqual(self.audit["baseline"]["facet_count"], 13)
        self.assertEqual(self.audit["baseline"]["form_definition_records"], 45)

    def test_all_facets_are_assessed_once(self):
        ids = [item["facet_id"] for item in self.audit["facet_audit"]]
        self.assertEqual(len(ids), 13)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), {"GEO", "TOP", "ELM", "SYS", "ACT", "MAT", "SCL", "CON", "GEN", "ANA", "VER", "USE", "INT"})

    def test_benchmark_sources_resolve(self):
        refs = {item["id"] for item in self.literature["references"]}
        for item in self.audit["benchmark_sources"]:
            self.assertIn(item["source_ref"], refs)

    def test_crosswalk_source_and_form_references_resolve(self):
        refs = {item["id"] for item in self.literature["references"]}
        forms = {item["form_id"] for item in self.matrix["records"]}
        for item in self.audit["benchmark_crosswalk"]:
            self.assertIn(item["benchmark_source"], refs)
            if item["usfo_match"]:
                for form_id in item["usfo_match"].split("; "):
                    self.assertIn(form_id, forms)

    def test_crosswalk_uses_controlled_match_types(self):
        allowed = {"exact", "partial", "missing_candidate", "unresolved"}
        self.assertTrue(self.audit["benchmark_crosswalk"])
        for item in self.audit["benchmark_crosswalk"]:
            self.assertIn(item["match_type"], allowed)

    def test_context_modules_are_explicit(self):
        ids = {item["id"] for item in self.audit["missing_context_modules"]}
        self.assertTrue({"CTX-STATE", "CTX-ACTION", "CTX-UNCERTAINTY", "CTX-PERFORMANCE", "CTX-LIFECYCLE", "CTX-ENV"}.issubset(ids))

    def test_audit_does_not_claim_exhaustive_coverage(self):
        self.assertIn("not an exhaustive", self.audit["scope"])
        self.assertTrue(self.audit["limitations"])
        self.assertTrue(all(item["status"] != "complete" for item in self.audit["facet_audit"]))


if __name__ == "__main__":
    unittest.main()
