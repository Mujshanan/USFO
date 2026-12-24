import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
class TaxonomyCrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tax=load("data/taxonomy.json")
        cls.cross=load("data/taxonomy_term_class_crosswalk.json")
        cls.classes=load("data/classes.json")["classes"]
    def test_all_taxonomy_terms_are_recorded_once(self):
        expected=sum(len((g.split(":",1)[1] if ":" in g else g).split(","))
                     for f in self.tax["facets"].values() for g in f["categories"])
        self.assertEqual(len(self.cross["records"]),expected)
        keys=[(r["facet"],r["category_group"],r["term"]) for r in self.cross["records"]]
        self.assertEqual(len(keys),len(set(keys)))
    def test_selected_and_candidate_references_resolve_in_same_facet(self):
        by_id={c["id"]:c for c in self.classes}
        for r in self.cross["records"]:
            for cid in r["class_ids"]+r.get("candidate_class_ids",[]):
                self.assertIn(cid,by_id)
                self.assertEqual(by_id[cid]["facet"],r["facet"])
    def test_context_resolves_duplicate_labels_without_losing_candidates(self):
        for r in self.cross["records"]:
            if len(r.get("candidate_class_ids",[]))>1:
                self.assertEqual(len(r["class_ids"]),1,(r["facet"],r["category_group"],r["term"]))
                self.assertEqual(r["resolution_status"],"resolved_contextually")
                self.assertEqual(r["resolution_method"],"exact-label-facet-and-taxonomy-parent")
                self.assertFalse(r["curation_required"])
                self.assertGreater(len(r["candidate_class_ids"]),len(r["class_ids"]))
    def test_unmapped_terms_are_explicit(self):
        for r in self.cross["records"]:
            if r["resolution_status"]=="unmapped":
                self.assertEqual(r["class_ids"],[])
                self.assertTrue(r["curation_required"])
    def test_duplicate_labels_have_qualified_display_labels(self):
        seen={}
        for c in self.classes:
            key=(c["facet"],c["label"].lower())
            seen.setdefault(key,[]).append(c)
        for group in seen.values():
            if len(group)>1:
                for c in group:
                    self.assertTrue(c.get("qualified_label"),c["id"])
    def test_summary_matches_records(self):
        for state in self.cross["resolution_status_values"]:
            self.assertEqual(self.cross["summary"][state],
                             sum(r["resolution_status"]==state for r in self.cross["records"]))
if __name__=="__main__": unittest.main()
