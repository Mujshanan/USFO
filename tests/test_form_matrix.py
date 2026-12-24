import csv
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(path): return json.loads((ROOT / path).read_text(encoding="utf-8"))
class StructuralFormMatrixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.matrix=load("data/form_classification_matrix.json")
        cls.classes=load("data/classes.json")["classes"]
        cls.mechanics=load("data/mechanics_families.json")["families"]
        with (ROOT/"data/form_classification_matrix.csv").open(encoding="utf-8",newline="") as f: cls.csv=list(csv.DictReader(f))
    def test_ids_and_csv_json_parity(self):
        records=self.matrix["records"]; ids=[r["form_id"] for r in records]
        self.assertEqual(len(ids),len(set(ids))); self.assertEqual(set(ids),{r["form_id"] for r in self.csv}); self.assertEqual(len(records),len(self.csv))
        self.assertGreaterEqual(len(records), 45)
    def test_references_and_facets_resolve(self):
        by_id={c["id"]:c for c in self.classes}; mids={m["id"] for m in self.mechanics}
        facets={"system_class_ids":"SYS","geometry_class_ids":"GEO","topology_class_ids":"TOP","element_class_ids":"ELM","action_class_ids":"ACT","material_class_ids":"MAT"}
        for r in self.matrix["records"]:
            self.assertIn(r["mechanics_family_id"],mids)
            for field,facet in facets.items():
                self.assertTrue(r[field],(r["form_id"],field))
                for cid in r[field]: self.assertIn(cid,by_id); self.assertEqual(by_id[cid]["facet"],facet)
            self.assertEqual(by_id[r["scale_class_id"]]["facet"],"SCL")
    def test_context_is_explicit_and_provisional(self):
        required={"hierarchy_level","structural_state","load_case_scope","boundary_condition_scope","analysis_idealization","context_status"}
        for r in self.matrix["records"]:
            self.assertTrue(required.issubset(r["classification_context"]))
            self.assertEqual(r["classification_context"]["context_status"],"incomplete-requires-project-specific-context")
            self.assertEqual(r["status"],"provisional-crosswalk")
    def test_multivalue_fields_are_arrays_and_csv_export_matches(self):
        fields=("system_class_ids","geometry_class_ids","topology_class_ids","element_class_ids","action_class_ids","material_class_ids")
        rows={r["form_id"]:r for r in self.csv}
        for r in self.matrix["records"]:
            for f in fields:
                self.assertIsInstance(r[f],list); self.assertEqual(rows[r["form_id"]][f].split("|"),r[f])
if __name__=="__main__": unittest.main()
