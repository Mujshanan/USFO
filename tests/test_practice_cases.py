import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PracticeCaseRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/practice_cases.json").read_text(encoding="utf-8")
        )

    def test_case_ids_are_unique(self):
        ids = [item["id"] for item in self.data["cases"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_each_case_has_evidence_and_sources(self):
        for item in self.data["cases"]:
            self.assertTrue(item["organization"], item["id"])
            self.assertTrue(item["workflow_type"], item["id"])
            self.assertIn("evidence_level", item, item["id"])
            self.assertTrue(item["evidence_scope"], item["id"])
            self.assertTrue(item["limitations"], item["id"])
            self.assertTrue(item["source_urls"], item["id"])
            for url in item["source_urls"]:
                self.assertTrue(url.startswith("https://"), item["id"])

    def test_topology_optimization_claim_is_explicit(self):
        for item in self.data["cases"]:
            self.assertIn("structural_topology_optimization", item, item["id"])
            if item["structural_topology_optimization"] is True:
                self.assertTrue(any("topology_optimization" in tag for tag in item["workflow_type"]), item["id"])

    def test_evidence_levels_are_declared(self):
        declared = set(self.data["evidence_levels"])
        for item in self.data["cases"]:
            self.assertIn(item["evidence_level"], declared, item["id"])

    def test_research_synthesis_has_source(self):
        for item in self.data["research_synthesis"]:
            self.assertTrue(item["source_url"].startswith("https://"), item["id"])
            self.assertTrue(item["study_type"], item["id"])


if __name__ == "__main__":
    unittest.main()
