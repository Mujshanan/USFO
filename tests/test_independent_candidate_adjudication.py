import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class IndependentCandidateAdjudicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads((ROOT / "data/independent_structural_type_inventory.json").read_text())
        cls.audit = json.loads((ROOT / "data/independent_candidate_adjudication.json").read_text())

    def test_adjudication_covers_exactly_the_candidate_inventory(self):
        source = {x["candidate_id"]: x["preferred_label"] for x in self.inventory["candidate_terms"]}
        adjudicated = {x["candidate_id"]: x["preferred_label"] for x in self.audit["classifications"]}
        self.assertEqual(source, adjudicated)
        self.assertEqual(len(adjudicated), 55)

    def test_statuses_and_mechanics_are_complete(self):
        allowed = set(self.audit["method"]["statuses"])
        for item in self.audit["classifications"]:
            self.assertIn(item["status"], allowed)
            for field in ("reason", "primary_mechanism", "context_dependency"):
                self.assertTrue(item[field])
            self.assertIn(item["confidence"], {"high", "medium", "low"})

    def test_no_unjustified_independent_type_count(self):
        self.assertIsNone(self.audit["summary"]["independent_type_count"])
        self.assertEqual(self.audit["summary"]["candidate_count"], 55)
        self.assertNotIn("independent_type", self.audit["summary"]["status_counts"])

    def test_all_supporting_sources_remain_traceable(self):
        known = {s["id"] for s in self.inventory["source_records"]}
        for candidate in self.inventory["candidate_terms"]:
            self.assertTrue(set(candidate["supporting_sources"]).issubset(known))


if __name__ == "__main__":
    unittest.main()
