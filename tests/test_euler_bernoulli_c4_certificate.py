from fractions import Fraction as Q

from examples.euler_bernoulli_c4_certificate import (
    determinant_lower_bound,
    determinant_polynomial,
    eigenvalue_lower_bound,
    trace_upper_bound,
    verify_exact_scalar_certificate,
)


def test_exact_scalar_certificate():
    assert verify_exact_scalar_certificate()


def test_polynomial_is_below_uniform_cutoff_at_reference_points():
    for b in (Q(3, 2), Q(2), Q(5, 2)):
        assert determinant_polynomial(b) < -27912


def test_uniform_bounds_are_exact_and_positive():
    assert determinant_lower_bound() == Q(1190912, 20503125)
    assert trace_upper_bound() == Q(119, 9)
    assert eigenvalue_lower_bound() == Q(10718208, 74573551871875)
    assert eigenvalue_lower_bound() > 0
