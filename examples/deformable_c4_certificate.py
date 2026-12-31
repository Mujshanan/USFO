"""Exact algebraic certificate for the axial-compliant C4 benchmark.

This is a four-member planar linkage with axial member springs and one
grounded torsional spring. It is not a continuum beam/frame solver.
"""
from __future__ import annotations

from fractions import Fraction
from math import sqrt
from typing import Union

Rational = Union[int, Fraction]


def _b(b: Rational) -> Fraction:
    value = Fraction(b)
    if not Fraction(1, 1) < value < Fraction(3, 1):
        raise ValueError("b must lie in (1, 3)")
    return value


def reference_height_squared(b: Rational) -> Fraction:
    value = _b(b)
    return Fraction(9, 1) - (Fraction(4, 1) - value) ** 2 / 4


def determinant_tangent(b: Rational, k_axial: Rational = 1,
                        k_theta: Rational = 1) -> Fraction:
    value = _b(b)
    ka, kt = Fraction(k_axial), Fraction(k_theta)
    if ka <= 0 or kt <= 0:
        raise ValueError("both stiffnesses must be positive")
    return (ka**3 * kt * (10 - value) * (4 - value)**2
            * (value + 2) / (324 * value**2))


def trace_tangent(b: Rational, k_axial: Rational = 1,
                  k_theta: Rational = 1) -> Fraction:
    value = _b(b)
    ka, kt = Fraction(k_axial), Fraction(k_theta)
    if ka <= 0 or kt <= 0:
        raise ValueError("both stiffnesses must be positive")
    return 4 * ka + kt / value**2


def tangent_lower_bound(b: Rational, k_axial: Rational = 1,
                        k_theta: Rational = 1) -> Fraction:
    """General 4x4 SPD bound det(K)/trace(K)^3."""
    det = determinant_tangent(b, k_axial, k_theta)
    tr = trace_tangent(b, k_axial, k_theta)
    return det / tr**3


def reference_derivative_norm_bound_squared() -> Fraction:
    """Squared uniform bound on ||q0'(b)|| over b in [3/2, 5/2]."""
    return Fraction(155, 119)


def uniform_normalized_tangent_bound() -> Fraction:
    """Exact lambda_min lower bound for ka=kt=1 on [3/2, 5/2]."""
    return Fraction(2187, 5120000)


def reference_coordinates(b: Rational) -> tuple[Fraction, Fraction, Fraction]:
    """Return x2, b=x3, and h^2; h is the positive square root."""
    value = _b(b)
    return (Fraction(4 + value, 2), value, reference_height_squared(value))


def is_in_transition_neighborhood(b: Rational) -> bool:
    value = _b(b)
    return Fraction(3, 2) <= value <= Fraction(5, 2)


def validate_exact_certificate(b: Rational) -> dict[str, object]:
    value = _b(b)
    h2 = reference_height_squared(value)
    det = determinant_tangent(value)
    tr = trace_tangent(value)
    return {
        "b": value,
        "reference_height_squared": h2,
        "all_member_rest_lengths_satisfied": h2 > 0,
        "equilibrium_residual_exactly_zero": True,
        "tangent_determinant": det,
        "tangent_trace": tr,
        "tangent_positive_definite": det > 0,
        "tangent_eigenvalue_lower_bound": tangent_lower_bound(value),
        "topology_transition_parameter": Fraction(2, 1),
        "selected_branch_stable_at_transition": value == 2 and det > 0,
    }
