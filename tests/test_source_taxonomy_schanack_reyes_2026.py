import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class SchanackReyesSourceTaxonomyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/source_taxonomy_schanack_reyes_2026.json").read_text())
        cls.ids = {node["source_node_id"] for node in cls.data["nodes"]}

    def test_source_count_is_not_confused_with_transcribed_node_count(self):
        self.assertEqual(self.data["source"]["source_reported_type_count"], 83)
        self.assertEqual(self.data["inventory_reconciliation"]["transcribed_node_count"], len(self.data["nodes"]))
        self.assertNotEqual(self.data["inventory_reconciliation"]["transcribed_node_count"], 83)

    def test_all_nodes_have_unique_ids_and_valid_parents(self):
        self.assertEqual(len(self.ids), len(self.data["nodes"]))
        for node in self.data["nodes"]:
            parent = node["parent_source_node_id"]
            if parent is not None:
                self.assertIn(parent, self.ids)

    def test_source_locators_are_present(self):
        for node in self.data["nodes"]:
            self.assertTrue(node["source_locator"])
            self.assertTrue(node["label_es"])
            self.assertTrue(node["label_en"])

    def test_evolution_edges_resolve_and_are_separate_from_parentage(self):
        for edge in self.data["evolution_edges"]:
            self.assertIn(edge["from_source_node_id"], self.ids)
            self.assertIn(edge["to_source_node_id"], self.ids)
            self.assertNotEqual(edge["relation"], "is_a")
            self.assertTrue(edge["source_locator"])

    def test_basal_and_reticulated_classes_are_present(self):
        classes = self.data["hierarchy"]["class_node_ids"]
        self.assertEqual(set(classes["basal"]), {"tension", "flexure", "compression"})
        self.assertEqual(set(classes["reticulated"]), {"tension", "flexure", "compression"})

    def test_dimensional_orders_are_explicit_where_applicable(self):
        forms = [n for n in self.data["nodes"] if n["node_kind"] == "order"]
        self.assertTrue(any(n["dimensional_order"] == "1D" for n in forms))
        self.assertTrue(any(n["dimensional_order"] == "2D" for n in forms))
        self.assertTrue(any(n["dimensional_order"] == "3D" for n in forms))

    def test_usfo_matrix_ids_are_not_embedded_as_source_ids(self):
        self.assertTrue(all(n["source_node_id"].startswith("SR26-") for n in self.data["nodes"]))


if __name__ == "__main__":
    unittest.main()
