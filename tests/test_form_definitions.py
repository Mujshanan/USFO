import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path): return json.loads((ROOT/path).read_text(encoding="utf-8"))
class FormDefinitionRegistryTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.matrix=load("data/form_classification_matrix.json")["records"]; cls.registry=load("data/form_definitions.json"); cls.literature={r["id"] for r in load("data/literature.json")["references"]}
 def test_one_definition_per_matrix_record(self):
  ids=[r["form_id"] for r in self.registry["records"]]; self.assertEqual(len(ids),len(set(ids))); self.assertEqual(set(ids),{r["form_id"] for r in self.matrix})
 def test_definitions_have_criteria_and_sources(self):
  for r in self.registry["records"]:
   self.assertTrue(r["definition"]); self.assertTrue(r["inclusion_criteria"]); self.assertTrue(r["exclusion_criteria"]); self.assertTrue(r["provenance"]["source_refs"]); self.assertTrue(set(r["provenance"]["source_refs"]).issubset(self.literature))
 def test_group_hierarchy_and_links_resolve(self):
  groups={g["id"]:g for g in self.registry["group_hierarchy"]}; self.assertEqual(len(groups),len(self.registry["group_hierarchy"]))
  for g in groups.values():
   if g["parent_group_id"] is not None:self.assertIn(g["parent_group_id"],groups)
  for r in self.registry["records"]:
   self.assertIn(r["broader_group_id"],groups)
   for related in r["related_form_ids"]:self.assertIn(related,{x["form_id"] for x in self.registry["records"]})
 def test_aliases_unique_per_entry(self):
  for r in self.registry["records"]:
   self.assertGreaterEqual(len(r["aliases"]),2)
   self.assertEqual(len(r["aliases"]),len(set(r["aliases"])))
   self.assertNotIn(r["preferred_label"],r["aliases"])
if __name__=="__main__":unittest.main()
