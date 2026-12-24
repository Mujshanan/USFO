import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def slug(value):
    value = re.sub(r"[^A-Za-z0-9]+", "-", value)
    return value.strip("-").upper()

class USFORegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.taxonomy = load_json("data/taxonomy.json")
        cls.registry = load_json("data/classes.json")
        cls.literature = load_json("data/literature.json")
        cls.schema = load_json("schema/design.schema.json")

    def test_class_ids_are_unique(self):
        ids = [item["id"] for item in self.registry["classes"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_parent_references_resolve(self):
        ids = {item["id"] for item in self.registry["classes"]}
        for item in self.registry["classes"]:
            if item.get("parent_id"):
                self.assertIn(item["parent_id"], ids, item["id"])

    def test_class_facets_exist(self):
        facets = set(self.taxonomy["facets"])
        for item in self.registry["classes"]:
            self.assertIn(item["facet"], facets, item["id"])

    def test_taxonomy_category_parents_exist(self):
        ids = {item["id"] for item in self.registry["classes"]}
        for facet, data in self.taxonomy["facets"].items():
            for group in data["categories"]:
                if ":" not in group:
                    continue
                subgroup = group.split(":", 1)[0]
                parent_id = f"USFO-{facet}-{slug(subgroup)}"
                self.assertIn(parent_id, ids, parent_id)

    def test_literature_ids_are_unique_and_sources_are_linked(self):
        refs = self.literature["references"]
        ids = [item["id"] for item in refs]
        self.assertEqual(len(ids), len(set(ids)))
        for item in refs:
            self.assertTrue(item["url"].startswith("https://"), item["id"])
            self.assertTrue(item["domain"], item["id"])

    def test_schema_is_json_schema_2020_12(self):
        self.assertEqual(
            self.schema["$schema"],
            "https://json-schema.org/draft/2020-12/schema",
        )
        self.assertIn("design", self.schema["properties"])

if __name__ == "__main__":
    unittest.main()
