import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path): return json.loads((ROOT/path).read_text(encoding="utf-8"))
class FormEvidenceAuditTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.audit=load("data/form_evidence_audit.json")
  cls.audit_data=load("data/clause_evidence_extraction.json")
  cls.registry=load("data/form_definitions.json")
  cls.literature=load("data/literature.json")["references"]
  cls.by_id={r["id"]:r for r in cls.literature}
 def test_audit_covers_every_definition(self):
  self.assertEqual({r["form_id"] for r in self.audit["records"]},{r["form_id"] for r in self.registry["records"]})
  self.assertEqual(len(self.audit["records"]),45)
 def test_every_evidence_reference_resolves(self):
  for record in self.audit["records"]:
   for item in record["evidence_items"]:
    self.assertIn(item["source_ref"],self.by_id)
    self.assertIn(item["relationship"],self.audit["evidence_levels"])
    self.assertIsInstance(item["full_text_clause_reviewed"], bool)
 def test_clause_evidence_has_locator_and_valid_source(self):
  dispositions={"supported","qualified","not_established"}
  for record in self.registry["records"]:
   for item in record.get("clause_evidence",[]):
    self.assertIn(item["source_ref"],self.by_id)
    self.assertIn(item["status"],dispositions)
    self.assertTrue(item["locator"]["value"])
    self.assertIn(item["locator"]["kind"],{"section","figure","table","equation","publisher_abstract"})
 def test_duplicate_ids_are_resolvable_aliases(self):
  for record in self.literature:
   if record.get("record_status")=="deprecated_alias":
    self.assertIn(record["canonical_id"],self.by_id)
    self.assertEqual(self.by_id[record["canonical_id"]].get("record_status"),"canonical")
 def test_definition_links_use_canonical_ids(self):
  aliases={r["id"] for r in self.literature if r.get("record_status")=="deprecated_alias"}
  for record in self.registry["records"]:
   self.assertFalse(aliases.intersection(record["provenance"]["source_refs"]))
 def test_reviewed_form_clause_extractions_are_nonempty(self):
  self.assertGreaterEqual(sum(bool(r.get("clause_evidence")) for r in self.registry["records"]),10)
if __name__=="__main__": unittest.main()

 def test_ontology_clause_matrix_covers_every_definition_and_criterion(self):
  matrix=self.audit_data.get("ontology_clause_reviews", [])
  registry={r["form_id"]:r for r in self.registry["records"]}
  self.assertEqual({r["form_id"] for r in matrix},set(registry))
  allowed={"partially_supported","qualified","not_reviewed","not_applicable_to_literature"}
  for item in matrix:
   form=registry[item["form_id"]]
   clauses=item["clauses"]
   self.assertEqual(len(clauses),1+len(form["inclusion_criteria"])+len(form["exclusion_criteria"]))
   self.assertEqual(clauses[0]["clause_text"],form["definition"])
   self.assertEqual([x["clause_text"] for x in clauses if x["clause_type"]=="inclusion"],form["inclusion_criteria"])
   self.assertEqual([x["clause_text"] for x in clauses if x["clause_type"]=="exclusion"],form["exclusion_criteria"])
   for clause in clauses:
    self.assertIn(clause["status"],allowed)
    for link in clause["evidence_links"]:
     self.assertIn(link["source_ref"],self.by_id)
     self.assertTrue(link["locator"]["value"])
