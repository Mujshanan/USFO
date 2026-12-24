import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class SourceReconstructionAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads((ROOT / "data/source_reconstruction_audit.json").read_text())
        cls.inventory = json.loads((ROOT / "data/independent_structural_type_inventory.json").read_text())
        cls.taxonomy = json.loads((ROOT / "data/source_taxonomy_schanack_reyes_2026.json").read_text())
        cls.crosswalk = json.loads((ROOT / "data/schanack_reyes_2026_usfo_crosswalk.json").read_text())

    def test_all_fifteen_sources_are_reconstructed_once(self):
        profiles = self.audit["source_set"]["source_profiles"]
        ids = [x["source_id"] for x in profiles]
        expected = {x["id"] for x in self.inventory["source_records"]}
        self.assertEqual(set(ids), expected)
        self.assertEqual(len(ids), 15)

    def test_candidate_links_are_grounded_in_inventory(self):
        candidates = {x["candidate_id"]: x for x in self.inventory["candidate_terms"]}
        for profile in self.audit["source_set"]["source_profiles"]:
            expected = {x["candidate_id"] for x in self.inventory["candidate_terms"]
                        if profile["source_id"] in x["supporting_sources"]}
            self.assertEqual(set(profile["linked_candidate_ids"]), expected)
            for candidate_id in profile["linked_candidate_ids"]:
                self.assertIn(profile["source_id"], candidates[candidate_id]["supporting_sources"])

    def test_taxonomy_and_crosswalk_counts_are_derived_not_hardcoded(self):
        recon = self.audit["schanack_reyes_taxonomy_reconciliation"]
        self.assertEqual(recon["source_taxonomy_node_count"], len(self.taxonomy["nodes"]))
        self.assertEqual(recon["crosswalk_record_count"], len(self.crosswalk["records"]))
        self.assertEqual(recon["terminal_taxonomic_record_count"],
                         sum(x["node_kind"] in {"form", "family", "variant"}
                             for x in self.taxonomy["nodes"]))
        self.assertIsNone(self.inventory["summary"]["independent_type_count"])

    def test_counting_units_remain_explicitly_unreconciled(self):
        self.assertEqual(
            self.audit["schanack_reyes_taxonomy_reconciliation"]["count_reconciliation_status"],
            "unresolved"
        )
        self.assertIn("at least", self.audit["schanack_reyes_taxonomy_reconciliation"]["qualifier"])


if __name__ == "__main__":
    unittest.main()
