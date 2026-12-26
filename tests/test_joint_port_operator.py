import math
import unittest

from examples.joint_port_operator import PlanarPinJoint, central_truss_joint_operator


class PlanarPinJointTests(unittest.TestCase):
    def test_central_merge_split_joint_is_constitutively_balanced(self):
        state = central_truss_joint_operator().solve()
        self.assertEqual(state["status"], "EQUILIBRIUM")
        self.assertLess(state["resultant_norm"], 1e-10)
        self.assertAlmostEqual(state["joint_position"][0], 0.0, places=10)
        self.assertAlmostEqual(state["joint_position"][1], 0.0, places=10)
        for force in state["port_forces"].values():
            self.assertAlmostEqual(math.hypot(*force), 1.0, places=10)
        self.assertEqual(state["connection_type"], "ideal_planar_pin")
        self.assertEqual(state["moment_about_joint"], 0.0)

    def test_same_geometry_different_rest_length_changes_port_force(self):
        remote = {"a": (1.0, 0.0), "b": (-1.0, 0.0),
                  "c": (0.0, 1.0), "d": (0.0, -1.0)}
        L0 = {k: 0.9 for k in remote}
        EA = {k: 10.0 for k in remote}
        first = PlanarPinJoint(remote, L0, EA).evaluate((0.0, 0.0))
        second = PlanarPinJoint(remote, {k: 0.8 for k in remote}, EA).evaluate((0.0, 0.0))
        self.assertNotEqual(first["port_forces"], second["port_forces"])

    def test_constitutive_change_can_break_equilibrium_at_same_state(self):
        remote = {"a": (1.0, 0.0), "b": (-1.0, 0.0),
                  "c": (0.0, 1.0), "d": (0.0, -1.0)}
        rest = {"a": 0.9, "b": 0.9, "c": 0.9, "d": 0.9}
        EA1 = {k: 10.0 for k in remote}
        EA2 = {"a": 10.0, "b": 10.0, "c": 20.0, "d": 10.0}
        r1 = PlanarPinJoint(remote, rest, EA1).evaluate((0.0, 0.0))
        r2 = PlanarPinJoint(remote, rest, EA2).evaluate((0.0, 0.0))
        self.assertLess(r1["resultant_norm"], 1e-12)
        self.assertGreater(r2["resultant_norm"], 1e-6)

    def test_rotation_covariance(self):
        remote = {"a": (1.0, 0.0), "b": (-1.0, 0.0),
                  "c": (0.0, 1.0), "d": (0.0, -1.0)}
        rest = {k: 0.9 for k in remote}
        EA = {k: 10.0 for k in remote}
        force = (0.3, -0.2)
        angle = 0.37
        c, s = math.cos(angle), math.sin(angle)
        rotate = lambda v: (c*v[0]-s*v[1], s*v[0]+c*v[1])
        original = PlanarPinJoint(remote, rest, EA, force).evaluate((0.0, 0.0))
        rotated = PlanarPinJoint({k: rotate(v) for k, v in remote.items()},
                                 rest, EA, rotate(force)).evaluate((0.0, 0.0))
        for label, vector in original["port_forces"].items():
            expected = rotate(vector)
            for actual, target in zip(rotated["port_forces"][label], expected):
                self.assertAlmostEqual(actual, target, places=12)
        self.assertAlmostEqual(rotated["resultant_norm"],
                               original["resultant_norm"], places=12)

    def test_solver_returns_unresolved_if_newton_cannot_close(self):
        remote = {"a": (1.0, 0.0), "b": (-1.0, 0.0)}
        model = PlanarPinJoint(remote, {"a": 1.0, "b": 1.0},
                               {"a": 1.0, "b": 1.0}, (0.0, 1.0))
        result = model.solve()
        self.assertEqual(result["status"], "UNRESOLVED")

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            PlanarPinJoint({"a": (1.0, 0.0), "b": (-1.0, 0.0)},
                           {"a": 0.0, "b": 1.0},
                           {"a": 1.0, "b": 1.0})


if __name__ == '__main__':\n    unittest.main()\n