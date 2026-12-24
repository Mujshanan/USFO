import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path): return json.loads((ROOT/path).read_text(encoding="utf-8"))
class FormEvidenceAuditTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.audit=load("data/form_evidence_audit.json")
  cls.registry=load("data/form_definitions.json")
  cls.literature={r["id"]:r for r in load("data/literature.json")["references"]}
 def test_audit_covers_every_definition(self):
  self.assertEqual({r["form_id"] for r in self.audit["records"]},{r["form_id"] for r in self.registry["records"]})
  self.assertEqual(len(self.audit["records"]),45)
 def test_every_evidence_reference_resolves(self):
  for record in self.audit["records"]:
   for item in record["evidence_items"]:
    self.assertIn(item["source_ref"],self.literature)
    self.assertIn(item["relationship"],self.audit["evidence_levels"])
    self.assertFalse(item["full_text_clause_reviewed"])
 def test_claims_are_not_promoted_without_clause_review(self):
  for record in self.audit["records"]:
   self.assertEqual(set(record["claim_reviews"].values()),{"not_yet_independently_verified"})
 def test_new_targeted_sources_are_linked(self):
  by_id={r["form_id"]:r for r in self.registry["records"]}
  self.assertIn("SH-04",by_id["USFO-FORM-CYLINDRICAL-SHELL"]["provenance"]["source_refs"])
  self.assertIn("RF-02",by_id["USFO-FORM-RECIPROCAL-FRAME"]["provenance"]["source_refs"])
  self.assertIn("DP-05",by_id["USFO-FORM-SCISSOR"]["provenance"]["source_refs"])
  self.assertIn("BR-06",by_id["USFO-FORM-EXTRADOSED-BRIDGE"]["provenance"]["source_refs"])
 def test_duplicate_url_groups_are_explicit(self):
  self.assertTrue(self.audit["duplicate_source_url_groups"])
if __name__=="__main__": unittest.main()
