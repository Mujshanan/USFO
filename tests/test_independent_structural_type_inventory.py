import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class IndependentStructuralTypeInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/independent_structural_type_inventory.json").read_text())

    def test_inventory_does_not_claim_to_reproduce_83(self):
        self.assertEqual(self.data["primary_reference"]["doi"], "10.3989/ic.7240")
        self.assertIsNone(self.data["summary"]["independent_type_count"])
        self.assertIn("not a target", self.data["method"]["reported_83"])

    def test_candidate_ids_are_unique(self):
        ids = [x["candidate_id"] for x in self.data["candidate_terms"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), self.data["summary"]["candidate_term_count"])

    def test_each_candidate_has_traceable_source_support(self):
        known = {x["id"] for x in self.data["source_records"]}
        for candidate in self.data["candidate_terms"]:
            self.assertTrue(candidate["preferred_label"])
            self.assertTrue(candidate["supporting_sources"])
            self.assertTrue(set(candidate["supporting_sources"]).issubset(known))
            self.assertEqual(candidate["counting_status"], "not_yet_counted_as_independent_type")

    def test_source_records_have_evidence_locators(self):
        self.assertGreaterEqual(len(self.data["source_records"]), 8)
        for source in self.data["source_records"]:
            self.assertTrue(source["url"])
            self.assertTrue(source["locator"])
            self.assertTrue(source["scope"])

    def test_author_inquiry_is_not_claimed_as_sent(self):
        self.assertEqual(self.data["primary_reference"]["contact_status"], "public_addresses_reported_on_journal_article; inquiry_not_sent")


if __name__ == "__main__":
    unittest.main()
