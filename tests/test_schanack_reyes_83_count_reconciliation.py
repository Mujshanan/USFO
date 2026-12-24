import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class SchanackReyes83CountReconciliationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads((ROOT / "data/schanack_reyes_2026_83_count_reconciliation.json").read_text())
        cls.taxonomy = json.loads((ROOT / "data/source_taxonomy_schanack_reyes_2026.json").read_text())

    def test_reported_count_is_not_misrepresented_as_node_count(self):
        self.assertEqual(self.audit["primary_source"]["reported_count"], 83)
        self.assertEqual(self.audit["observed_inventory"]["form_nodes"], 41)
        self.assertEqual(self.audit["observed_inventory"]["family_nodes"], 41)
        self.assertEqual(self.audit["observed_inventory"]["variant_nodes"], 23)
        self.assertEqual(self.audit["observed_inventory"]["structural_taxon_records"], 105)

    def test_source_attribution_is_explicitly_not_disclosed(self):
        self.assertEqual(self.audit["source_by_source_reconciliation"]["attribution_status"], "not_reconstructable_from_article")
        self.assertEqual(len(self.audit["source_references"]), 15)
        self.assertTrue(all(x["count_attribution"] == "not_disclosed" for x in self.audit["source_references"]))

    def test_every_transcribed_structural_node_is_in_the_audit(self):
        expected = {n["source_node_id"] for n in self.taxonomy["nodes"] if n["node_kind"] in {"form", "family", "variant"}}
        actual = {n["source_node_id"] for n in self.audit["taxonomy_source_nodes"]}
        self.assertEqual(expected, actual)

    def test_node_references_and_locators_are_preserved(self):
        for node in self.audit["taxonomy_source_nodes"]:
            self.assertTrue(node["source_locator"])
            self.assertTrue(node["label_en"])
        self.assertTrue(self.audit["primary_source"]["locators"]["supplement"])

    def test_audit_does_not_claim_83_exactly_reconstructed(self):
        self.assertEqual(self.audit["status"], "audited_unreconciled_source_count")
        self.assertIn("not possible", self.audit["conclusion"].lower())

    def test_reconciliation_counts_sum_to_105(self):
        counts = self.audit["observed_inventory"]
        self.assertEqual(counts["form_nodes"] + counts["family_nodes"] + counts["variant_nodes"], 105)


if __name__ == "__main__":
    unittest.main()
