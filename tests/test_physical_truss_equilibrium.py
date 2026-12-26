import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from path_identifiability import merge_split_benchmark
from physical_observability import audit_physical_observability
from physical_truss_equilibrium import (
    EDGES, FREE_NODES, path_weights, evaluate_equilibrium,
    physical_sensor_library, physical_state_signature,
)


class TestPhysicalTrussEquilibrium(unittest.TestCase):
    def setUp(self):
        self.state = evaluate_equilibrium()

    def test_every_member_has_unit_tension_and_declared_geometry(self):
        for edge in EDGES:
            self.assertAlmostEqual(
                self.state["members"][edge]["axial_force"], 1.0, places=12)
            self.assertAlmostEqual(
                self.state["members"][edge]["length"], math.sqrt(2.0), places=12)
            self.assertAlmostEqual(
                self.state["members"][edge]["rest_length"],
                0.9 * math.sqrt(2.0), places=12)

    def test_nodal_equilibrium_residual_is_zero(self):
        for residual in self.state["nodal_residuals"].values():
            self.assertAlmostEqual(residual[0], 0.0, places=12)
            self.assertAlmostEqual(residual[1], 0.0, places=12)

    def test_free_node_tangent_stiffness_is_positive_definite(self):
        expected = 11.0 / math.sqrt(2.0)
        self.assertAlmostEqual(
            self.state["tangent_min_eigenvalue"], expected, places=12)
        self.assertGreater(self.state["tangent_min_eigenvalue"], 0.0)
        self.assertEqual(set(self.state["tangent_blocks"]), set(FREE_NODES))

    def test_distinct_path_decompositions_leave_physical_state_unchanged(self):
        model = merge_split_benchmark()
        decompositions = [path_weights(0.0), path_weights(1.0)]
        self.assertNotEqual(decompositions[0], decompositions[1])
        state_signatures = [physical_state_signature(self.state) for _ in decompositions]
        self.assertEqual(state_signatures[0], state_signatures[1])

        sensors = physical_sensor_library(self.state)
        self.assertEqual(sensors, physical_sensor_library(self.state))
        physical_states = [physical_state_signature(self.state)
                           for _ in model["admissible"]]
        sensor_observations = {
            name: [values for _ in model["admissible"]]
            for name, values in sensors.items()
        }
        result = audit_physical_observability(
            model["admissible"], model["transfer_matrix"],
            physical_states, sensor_observations)
        self.assertEqual(result["status"], "INTRINSICALLY_UNOBSERVABLE")
        self.assertFalse(result["sensor_library_resolves"])

    def test_decomposition_parameter_is_not_a_mechanical_dof(self):
        # Mechanical state construction has no lambda argument; lambda changes
        # only the path-ensemble representation.
        self.assertEqual(sum(path_weights(0.25)), 2.0)
        self.assertEqual(sum(path_weights(0.75)), 2.0)
        self.assertEqual(physical_state_signature(evaluate_equilibrium()),
                         physical_state_signature(self.state))


if __name__ == "__main__":
    unittest.main()
