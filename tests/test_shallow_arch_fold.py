import sys
import unittest
from fractions import Fraction
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
from shallow_arch_fold import (equilibrium_polynomial, fold_interval_certificate,
    load_curve_root_brackets, tangent_sign_at_rational_height)

class TestShallowArchFold(unittest.TestCase):
    def test_exact_fold_enclosures(self):
        c = fold_interval_certificate()
        self.assertLess(c["length_lower"]**3, 80)
        self.assertGreater(c["length_upper"]**3, 80)
        self.assertLess(c["height_lower"], c["height_upper"])
        self.assertLess(c["load_lower"], c["load_upper"])
        self.assertGreater(c["load_lower"], Fraction(1027, 10000))
        self.assertLess(c["load_upper"], Fraction(1029, 10000))
    def test_tangent_sign_changes_once(self):
        self.assertEqual(tangent_sign_at_rational_height(1), "negative")
        self.assertEqual(tangent_sign_at_rational_height(2), "positive")
        self.assertEqual(tangent_sign_at_rational_height(3), "positive")
    def test_two_equilibria_at_rational_load(self):
        r = load_curve_root_brackets()
        self.assertEqual(r["load"], Fraction(1, 10))
        self.assertEqual(r["lower_polynomial_signs"], (True, True))
        self.assertEqual(r["upper_polynomial_signs"], (True, True))
        self.assertLess(r["lower_branch_bracket"][1], Fraction(1601, 1000))
        self.assertGreater(r["upper_branch_bracket"][0], Fraction(16022, 10000))
    def test_equilibrium_polynomial_is_exact(self):
        self.assertIsInstance(equilibrium_polynomial(Fraction(1), Fraction(1, 10)), Fraction)
if __name__ == "__main__":
    unittest.main()
