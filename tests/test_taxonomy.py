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
        cls.examples = load_json("examples/structural-model-examples.json")["examples"]
        cls.mechanics = load_json("data/mechanics_families.json")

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

    def test_new_symmetry_and_invariant_mechanics_sources_are_registered(self):
        refs = {item["id"]: item for item in self.literature["references"]}
        required = {"SYM-RIG-01", "SYM-RIG-02", "DUAL-01", "SYM-STRESS-01"}
        self.assertTrue(required.issubset(refs))
        self.assertIn("global uniqueness", " ".join(refs["SYM-RIG-01"]["supports"]))
        self.assertIn("non-free", " ".join(refs["SYM-RIG-02"]["scope_note"]))
        self.assertIn("superstability", " ".join(refs["DUAL-01"]["supports"]))
        self.assertIn("averaging", " ".join(refs["SYM-STRESS-01"]["supports"]))

    def test_schema_is_json_schema_2020_12(self):
        self.assertEqual(
            self.schema["$schema"],
            "https://json-schema.org/draft/2020-12/schema",
        )
        self.assertIn("design", self.schema["properties"])
        self.assertIn("structural_model", self.schema["properties"]["design"]["properties"])

    def test_structural_model_examples_cover_six_dimensions(self):
        required = {"geometry", "topology", "elements", "materials", "boundary_conditions", "mechanics"}
        self.assertGreaterEqual(len(self.examples), 5)
        for example in self.examples:
            model = example["structural_model"]
            self.assertTrue(required.issubset(model), example["id"])
            self.assertTrue(model["elements"], example["id"])
            self.assertTrue(model["mechanics"]["dominant_actions"], example["id"])

    def test_geometry_and_topology_are_separate_dimensions(self):
        models = [item["structural_model"] for item in self.examples]
        self.assertTrue(all("representation" in m["geometry"] for m in models))
        self.assertTrue(all("representation" in m["topology"] for m in models))
        self.assertNotEqual(models[0]["geometry"]["representation"], models[0]["topology"]["representation"])

    def test_element_and_condition_identifiers_are_unique(self):
        for example in self.examples:
            model = example["structural_model"]
            element_ids = [e["element_id"] for e in model["elements"]]
            condition_ids = [c["condition_id"] for c in model["boundary_conditions"]]
            self.assertEqual(len(element_ids), len(set(element_ids)), example["id"])
            self.assertEqual(len(condition_ids), len(set(condition_ids)), example["id"])

    def test_hybrid_composition_and_time_state_are_supported(self):
        adaptive = next(x["structural_model"] for x in self.examples if x["id"] == "EX-ADAPTIVE-001")
        self.assertEqual(adaptive["model_scope"], "hybrid_representation")
        self.assertIn("state", adaptive)
        self.assertIn("configuration", adaptive["state"])


    def test_mechanics_family_definitions_are_complete(self):
        families = self.mechanics["families"]
        self.assertEqual(len(families), 7)
        ids = [x["id"] for x in families]
        self.assertEqual(len(ids), len(set(ids)))
        for family in families:
            self.assertTrue(family["definition"], family["id"])
            self.assertTrue(family["inclusion_criteria"], family["id"])
            self.assertTrue(family["exclusion_criteria"], family["id"])
            self.assertTrue(family["source_refs"], family["id"])

    def test_mechanics_family_references_resolve(self):
        refs = {x["id"] for x in self.literature["references"]}
        for family in self.mechanics["families"]:
            for ref in family["source_refs"]:
                self.assertIn(ref, refs, family["id"])

if __name__ == "__main__":
    unittest.main()
