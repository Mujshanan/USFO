import unittest
from fractions import Fraction
from examples.shallow_arch_bending_fold import (
    equilibrium_load, equilibrium_residual, fold_certificate,
    internal_energy, tangent_derivative, tangent_stiffness,
)


class ShallowArchBendingFoldTests(unittest.TestCase):
    def test_rational_simple_fold_certificate(self):
        cert = fold_certificate()
        self.assertLess(cert["y_lower"], cert["y_upper"])
        self.assertLess(cert["tangent_left_upper"], 0)
        self.assertGreater(cert["tangent_right_lower"], 0)
        self.assertGreater(cert["tangent_derivative_lower_bound"], Fraction(8,100))
        self.assertGreater(cert["load_lower"], Fraction(12810,100000))
        self.assertLess(cert["load_upper"], Fraction(12812,100000))
        self.assertTrue(cert["simple_fold"])

    def test_fold_is_a_stationary_point_of_load_curve(self):
        cert = fold_certificate()
        y = (float(cert["y_lower"])+float(cert["y_upper"]))/2
        p = equilibrium_load(y)
        self.assertLess(abs(equilibrium_residual(y,p)), 1e-14)
        self.assertLess(abs(tangent_stiffness(y)), 1e-6)
        self.assertGreater(tangent_derivative(y), 0.08)

    def test_bending_energy_is_zero_at_stress_free_rise(self):
        self.assertLess(internal_energy(3.0-1e-12), 1e-22)

    def test_load_continuation_has_opposite_tangent_signs(self):
        cert = fold_certificate()
        y0, y1 = float(cert["y_lower"]), float(cert["y_upper"])
        self.assertLess(tangent_stiffness(y0), 0)
        self.assertGreater(tangent_stiffness(y1), 0)
        self.assertGreater(equilibrium_load(y0), 0)
        self.assertGreater(equilibrium_load(y1), 0)

    def test_invalid_bending_stiffness_rejected(self):
        with self.assertRaises(ValueError):
            internal_energy(2.0, 0.0)


if __name__ == "__main__":
    unittest.main()
