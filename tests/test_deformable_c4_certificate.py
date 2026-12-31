import unittest
from fractions import Fraction

from examples.deformable_c4_certificate import (
    determinant_tangent,
    is_in_transition_neighborhood,
    reference_derivative_norm_bound_squared,
    reference_height_squared,
    tangent_lower_bound,
    trace_tangent,
    uniform_normalized_tangent_bound,
    validate_exact_certificate,
)


class DeformableC4CertificateTests(unittest.TestCase):
    def test_reference_geometry_is_real_on_declared_interval(self):
        for b in (Fraction(3, 2), Fraction(2), Fraction(5, 2)):
            self.assertGreater(reference_height_squared(b), 0)

    def test_exact_tangent_determinant_is_positive(self):
        for b in (Fraction(3, 2), Fraction(2), Fraction(5, 2)):
            self.assertGreater(determinant_tangent(b), 0)
            self.assertGreater(trace_tangent(b), 0)
            self.assertGreater(tangent_lower_bound(b), 0)

    def test_exact_transition_branch_is_stable(self):
        cert = validate_exact_certificate(Fraction(2))
        self.assertTrue(cert["equilibrium_residual_exactly_zero"])
        self.assertTrue(cert["tangent_positive_definite"])
        self.assertTrue(cert["selected_branch_stable_at_transition"])

    def test_uniform_tangent_bound_is_positive_and_conservative(self):
        delta = uniform_normalized_tangent_bound()
        self.assertEqual(delta, Fraction(2187, 5120000))
        for b in (Fraction(3, 2), Fraction(7, 4), Fraction(2),
                  Fraction(9, 4), Fraction(5, 2)):
            self.assertGreaterEqual(tangent_lower_bound(b), delta)

    def test_reference_branch_sensitivity_bound(self):
        self.assertEqual(reference_derivative_norm_bound_squared(),
                         Fraction(155, 119))

    def test_neighborhood_membership(self):
        self.assertTrue(is_in_transition_neighborhood(Fraction(3, 2)))
        self.assertTrue(is_in_transition_neighborhood(Fraction(2)))
        self.assertTrue(is_in_transition_neighborhood(Fraction(5, 2)))
        self.assertFalse(is_in_transition_neighborhood(Fraction(4, 3)))

    def test_invalid_stiffness_rejected(self):
        with self.assertRaises(ValueError):
            determinant_tangent(Fraction(2), k_axial=0)
        with self.assertRaises(ValueError):
            determinant_tangent(Fraction(2), k_theta=-1)


if __name__ == "__main__":
    unittest.main()
