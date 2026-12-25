import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from path_identifiability import merge_split_benchmark
from physical_observability import audit_physical_observability


class TestPhysicalObservabilityObstruction(unittest.TestCase):
    def setUp(self):
        self.model = merge_split_benchmark()
        self.ensembles = self.model["admissible"]
        self.transfer = self.model["transfer_matrix"]

    def test_same_physical_state_makes_deterministic_sensors_blind(self):
        state = ("same-stress-field", "same-displacement-field",
                 "same-strain-field")
        states = [state for _ in self.ensembles]
        sensors = {
            "interface-resultants": [(1, 0, 0)] * len(states),
            "strain-gauge-array": [(0.012, -0.004)] * len(states),
            "displacement-probes": [(0.1, 0.2)] * len(states),
        }
        result = audit_physical_observability(
            self.ensembles, self.transfer, states, sensors)
        self.assertEqual(result["status"], "INTRINSICALLY_UNOBSERVABLE")
        self.assertTrue(result["physical_state_constant_on_transfer_fibers"])
        self.assertFalse(result["sensor_library_resolves"])

    def test_sensor_varying_at_same_state_is_inconsistent(self):
        states = [("same-state",)] * len(self.ensembles)
        sensors = {"claimed-path-sensor": [0, 1, 0.5]}
        result = audit_physical_observability(
            self.ensembles, self.transfer, states, sensors)
        self.assertEqual(result["status"], "INCONSISTENT_SENSOR_MODEL")

    def test_independent_physical_state_can_resolve_fiber(self):
        # Abstract positive control only; not asserted to exist physically.
        states = [("state-A",), ("state-B",), ("state-C",)]
        sensors = {"independent-observable": ["A", "B", "C"]}
        result = audit_physical_observability(
            self.ensembles, self.transfer, states, sensors)
        self.assertEqual(result["status"], "PHYSICAL_SENSOR_LIBRARY_IDENTIFIES")
        self.assertTrue(result["sensor_library_resolves"])


if __name__ == "__main__":
    unittest.main()
