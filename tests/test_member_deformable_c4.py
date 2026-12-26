import unittest
from fractions import Fraction
from math import isclose
from examples.member_deformable_c4 import (
    equilibrium_residual, exact_branch_certificate, potential,
    reference_branch, tangent_stiffness,
)


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


class MemberDeformableC4Tests(unittest.TestCase):
    def test_exact_determinant_and_uniform_bound(self):
        for b in (Fraction(3,2), Fraction(2), Fraction(5,2)):
            cert = exact_branch_certificate(b)
            self.assertGreater(cert["det_tangent"], Fraction(1,108))
            self.assertTrue(cert["positive_definite"])

    def test_nonunit_stiffnesses(self):
        b, ka, kt = Fraction(7,4), Fraction(5,2), Fraction(3,2)
        cert = exact_branch_certificate(b, ka, kt)
        self.assertEqual(cert["det_tangent"], ka**3*kt*cert["det_jacobian_squared"])

    def test_zero_energy_equilibrium(self):
        for b in (1.25, 1.5, 2.0, 2.5, 2.75):
            q = reference_branch(b)
            self.assertLess(potential(q,b), 1e-25)
            self.assertTrue(all(abs(v)<1e-12 for v in equilibrium_residual(q,b)))

    def test_full_tangent_symmetric_and_positive_definite(self):
        for b in (1.25, 1.5, 2.0, 2.5, 2.75):
            q = reference_branch(b)
            k = tangent_stiffness(q,b)
            for i in range(4):
                for j in range(4):
                    self.assertTrue(isclose(k[i][j], k[j][i], abs_tol=1e-12))
            leading1 = k[0][0]
            leading2 = k[0][0]*k[1][1]-k[0][1]*k[1][0]
            leading3 = det3([row[:3] for row in k[:3]])
            leading4 = float(exact_branch_certificate(Fraction(str(b)))["det_tangent"])
            self.assertTrue(all(v>0 for v in (leading1,leading2,leading3,leading4)))

    def test_rigid_toggle_is_not_elastic_branch_singularity(self):
        for b in (Fraction(199,100), Fraction(2), Fraction(201,100)):
            self.assertGreater(exact_branch_certificate(b)["det_tangent"], 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            exact_branch_certificate(Fraction(1))
        with self.assertRaises(ValueError):
            exact_branch_certificate(Fraction(2), 0, 1)


if __name__ == "__main__":
    unittest.main()
