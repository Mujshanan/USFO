import unittest
from fractions import Fraction

from examples.mechanically_coupled_c4 import (
    center_distance_squared,
    feasibility_margin,
    stable_branch_certificate,
    toggle_branch_status,
    topology_transition_parameter,
)


class MechanicallyCoupledC4Tests(unittest.TestCase):
    def test_topology_transition_is_exactly_two(self):
        self.assertEqual(topology_transition_parameter(), Fraction(2, 1))

    def test_selected_stable_branch_exists_and_is_regular_on_both_sides(self):
        for b in (Fraction(3, 2), Fraction(2, 1), Fraction(5, 2)):
            cert = stable_branch_certificate(b)
            self.assertGreater(cert["circle_intersection_margin"], 0)
            self.assertEqual(cert["equilibrium_residual"], 0)
            self.assertEqual(cert["tangent_stiffness"], 1)
            self.assertTrue(cert["equilibrium_regular"])
            self.assertTrue(cert["strictly_stable_in_reduced_mode"])

    def test_phi_pi_branch_meets_the_toggle_at_b_two(self):
        self.assertEqual(toggle_branch_status(Fraction(3, 2)), "interior_feasible")
        self.assertEqual(toggle_branch_status(Fraction(2, 1)), "toggle_boundary")
        self.assertEqual(toggle_branch_status(Fraction(5, 2)), "infeasible")

    def test_exact_geometry_matches_four_bar_circle_condition(self):
        b = Fraction(5, 2)
        self.assertEqual(center_distance_squared(b, Fraction(1, 1)), Fraction(9, 4))
        self.assertGreater(feasibility_margin(b, Fraction(1, 1)), 0)
        self.assertLess(feasibility_margin(b, Fraction(-1, 1)), 0)


if __name__ == "__main__":
    unittest.main()
