import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from physical_truss_equilibrium import evaluate_equilibrium
from joint_transfer_relation import central_joint_ports, joint_transfer_relation


class TestJointTransferRelation(unittest.TestCase):
    def test_central_truss_has_unique_pair_block_partition(self):
        result = joint_transfer_relation(central_joint_ports(evaluate_equilibrium()))
        self.assertEqual(result["status"], "UNIQUE")
        self.assertEqual(result["partitions"], ((("a", "e"), ("b", "d")),))

    def test_three_way_equilibrium_is_one_minimal_three_port_group(self):
        r3 = math.sqrt(3.0)
        ports = {"a": (1.0, 0.0), "b": (-0.5, r3/2),
                 "c": (-0.5, -r3/2)}
        result = joint_transfer_relation(ports)
        self.assertEqual(result["status"], "UNIQUE")
        self.assertEqual(result["partitions"], ((("a", "b", "c"),),))

    def test_balanced_four_way_without_pairs_is_one_group(self):
        ports = {"a": (1.0, 0.0), "b": (0.0, 1.0),
                 "c": (-0.6, -0.8), "d": (-0.4, -0.2)}
        result = joint_transfer_relation(ports)
        self.assertEqual(result["status"], "UNIQUE")
        self.assertEqual(result["partitions"], ((("a", "b", "c", "d"),),))

    def test_repeated_collinear_ports_have_multiple_partitions(self):
        ports = {"a": (1.0, 0.0), "b": (1.0, 0.0),
                 "c": (-1.0, 0.0), "d": (-1.0, 0.0)}
        result = joint_transfer_relation(ports)
        self.assertEqual(result["status"], "MULTIPLE")
        self.assertEqual(len(result["partitions"]), 2)

    def test_external_load_is_an_explicit_balance_port(self):
        ports = {"a": (1.0, 0.0), "b": (0.0, 1.0)}
        result = joint_transfer_relation(ports, external_force=(-1.0, -1.0))
        self.assertEqual(result["status"], "UNIQUE")
        self.assertEqual(result["partitions"],
                         ((("a", "b", "@external"),),))

    def test_non_equilibrated_ports_are_infeasible(self):
        result = joint_transfer_relation({"a": (1.0, 0.0), "b": (0.0, 1.0)})
        self.assertEqual(result["status"], "INFEASIBLE")

    def test_planar_wrench_requires_force_and_moment_balance(self):
        balanced = joint_transfer_relation({
            "left": (1.0, 0.0, 2.0), "right": (-1.0, 0.0, -2.0)
        })
        self.assertEqual(balanced["status"], "UNIQUE")
        unbalanced_couple = joint_transfer_relation({
            "left": (1.0, 0.0, 0.0), "right": (-1.0, 0.0, 0.1)
        })
        self.assertEqual(unbalanced_couple["status"], "INFEASIBLE")

    def test_spatial_wrench_vector_dimension(self):
        result = joint_transfer_relation({
            "left": (1.0, 0.0, 0.0, 0.0, 0.0, 0.0),
            "right": (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0),
        })
        self.assertEqual(result["status"], "UNIQUE")

    def test_spatial_wrench_rejects_residual_moment_component(self):
        result = joint_transfer_relation({
            "left": (1.0, 0.0, 0.0, 0.0, 0.0, 0.0),
            "right": (-1.0, 0.0, 0.0, 0.0, 0.0, 0.25),
        })
        self.assertEqual(result["status"], "INFEASIBLE")
        self.assertAlmostEqual(result["total_resultant"][-1], 0.25)

    def test_external_wrench_matches_port_dimension(self):
        result = joint_transfer_relation(
            {"a": (1.0, 0.0, 0.0), "b": (0.0, 1.0, 0.0)},
            external_force=(-1.0, -1.0, 0.0),
        )
        self.assertEqual(result["status"], "UNIQUE")

    def test_zero_force_port_is_unresolved(self):
        result = joint_transfer_relation({"a": (0.0, 0.0), "b": (1.0, 0.0),
                                           "c": (-1.0, 0.0)})
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["degenerate_zero_force_ports"], ("a",))

    def test_port_limit_fails_closed(self):
        result = joint_transfer_relation(
            {"a": (1.0, 0.0), "b": (-1.0, 0.0)}, max_ports=1)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["reason"], "max_ports_exceeded")

    def test_partition_limit_fails_closed(self):
        ports = {"a": (1.0, 0.0), "b": (1.0, 0.0),
                 "c": (-1.0, 0.0), "d": (-1.0, 0.0)}
        result = joint_transfer_relation(ports, max_partitions=1)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertEqual(result["reason"], "max_partitions_exceeded")

    def test_empty_port_set_is_rejected(self):
        with self.assertRaises(ValueError):
            joint_transfer_relation({})

    def test_nonfinite_force_is_rejected(self):
        with self.assertRaises(ValueError):
            joint_transfer_relation({"a": (float("nan"), 0.0)})


if __name__ == "__main__":
    unittest.main()
