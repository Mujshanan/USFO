import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TestStructuralFormConnectivityGraph(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = json.loads((ROOT / "data/structural_form_connectivity_graph.json").read_text())
        cls.doc = (ROOT / "docs/STRUCTURAL_FORM_CONNECTIVITY_GRAPH.md").read_text()

    def test_graph_identity_and_cautious_status(self):
        self.assertEqual(self.graph["graph_id"], "USFO-STRATUM-CONNECTIVITY-001")
        self.assertEqual(self.graph["status"], "candidate-graph-unvalidated")
        self.assertIn("not experimentally or numerically validated",
                      self.graph["claim_boundary"])

    def test_node_and_edge_ids_are_unique(self):
        for key in ("nodes", "edges"):
            ids = [x["id"] for x in self.graph[key]]
            self.assertEqual(len(ids), len(set(ids)))

    def test_all_edges_have_existing_endpoints(self):
        node_ids = {x["id"] for x in self.graph["nodes"]}
        for edge in self.graph["edges"]:
            self.assertIn(edge["source"], node_ids)
            self.assertIn(edge["target"], node_ids)

    def test_all_edges_have_domain_checks_and_status(self):
        for edge in self.graph["edges"]:
            self.assertTrue(edge["validity_domain"])
            self.assertGreaterEqual(len(edge["required_checks"]), 2)
            self.assertEqual(edge["status"], "candidate_unvalidated")
            self.assertIn(edge["preservation"], {f"MP-{i}" for i in range(5)})

    def test_no_unvalidated_edge_is_counted_as_validated(self):
        validated = [e for e in self.graph["edges"] if e["status"] == "validated"]
        self.assertEqual(len(validated), self.graph["connectivity_interpretation"]["current_validated_edge_count"])
        self.assertEqual(len(validated), 0)
        self.assertEqual(self.graph["connectivity_interpretation"]["current_mp2_or_higher_edge_count"], 0)

    def test_required_benchmarks_are_present(self):
        ids = {e["id"] for e in self.graph["edges"]}
        required = {"TR-BEAM-TO-TRUSS", "TR-ARCH-TO-TIED-ARCH",
                    "TR-CABLE-NET-TO-MEMBRANE", "TR-PLANAR-TO-SPATIAL-TRUSS",
                    "TR-BENDING-ACTIVE-TO-CABLE", "TR-TENSEGRITY-DEPLOYMENT"}
        self.assertTrue(required.issubset(ids))

    def test_document_does_not_claim_proven_connectivity(self):
        self.assertIn("validated edges: 0", self.doc)
        self.assertIn("not a verified graph", self.doc)
        self.assertIn("MP-2", self.doc)

if __name__ == "__main__":
    unittest.main()
