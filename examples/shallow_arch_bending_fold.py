"""Geometrically nonlinear two-bar arch with axial and apex-hinge bending energy.

This is a symmetric one-coordinate arch reduction, not a distributed Euler-
Bernoulli frame element. Its load fold is certified with rational intervals.
"""
from __future__ import annotations
from fractions import Fraction
from math import atan, cos, sin, sqrt
from typing import TypeAlias

Q: TypeAlias = Fraction


def _check_y(y: float) -> None:
    if not 0.0 < y <= 3.0:
        raise ValueError("y must lie in (0, 3]")


def alpha(y: float) -> float:
    _check_y(y)
    return 2.0 * atan(4.0 / y)


def alpha_prime(y: float) -> float:
    return -8.0 / (y*y + 16.0)


def alpha_second(y: float) -> float:
    return 16.0*y / (y*y + 16.0)**2


def alpha_third(y: float) -> float:
    return 16.0*(16.0-3.0*y*y) / (y*y+16.0)**3


def internal_energy(y: float, bending_stiffness: float = 0.1) -> float:
    _check_y(y)
    if bending_stiffness <= 0:
        raise ValueError("bending stiffness must be positive")
    length = sqrt(16.0+y*y)
    delta = alpha(y)-alpha(3.0)
    axial = (length-5.0)**2/5.0
    bending = 0.5*bending_stiffness*delta*delta
    return axial+bending


def equilibrium_residual(y: float, load: float,
                         bending_stiffness: float = 0.1) -> float:
    _check_y(y)
    if bending_stiffness <= 0:
        raise ValueError("bending stiffness must be positive")
    length = sqrt(16.0+y*y)
    delta = alpha(y)-alpha(3.0)
    axial_gradient = 2.0*(length-5.0)*y/(5.0*length)
    bending_gradient = bending_stiffness*delta*alpha_prime(y)
    return axial_gradient+bending_gradient+load


def tangent_stiffness(y: float, bending_stiffness: float = 0.1) -> float:
    _check_y(y)
    if bending_stiffness <= 0:
        raise ValueError("bending stiffness must be positive")
    length = sqrt(16.0+y*y)
    delta = alpha(y)-alpha(3.0)
    axial = 0.4*(y*y/(length*length)+16.0*(length-5.0)/(length**3))
    bending = bending_stiffness*(alpha_prime(y)**2+delta*alpha_second(y))
    return axial+bending


def tangent_derivative(y: float, bending_stiffness: float = 0.1) -> float:
    """Derivative of tangent stiffness; equals F_yy at fixed load."""
    _check_y(y)
    if bending_stiffness <= 0:
        raise ValueError("bending stiffness must be positive")
    length = sqrt(16.0+y*y)
    delta = alpha(y)-alpha(3.0)
    axial = 96.0*y/(length**5)
    bending = bending_stiffness*(
        3.0*alpha_prime(y)*alpha_second(y)+delta*alpha_third(y)
    )
    return axial+bending


def equilibrium_load(y: float, bending_stiffness: float = 0.1) -> float:
    """Positive downward load P(y) for which y is an equilibrium."""
    _check_y(y)
    length = sqrt(16.0+y*y)
    delta = alpha(y)-alpha(3.0)
    return (
        0.4*y*(5.0-length)/length
        - bending_stiffness*delta*alpha_prime(y)
    )


def _atan_bounds(x: Q, terms: int = 120) -> tuple[Q, Q]:
    """Alternating-series rational enclosure for atan(x), 0 <= x < 1."""
    if not 0 <= x < 1:
        raise ValueError("atan enclosure requires 0 <= x < 1")
    total, power = Q(0), x
    for k in range(terms):
        term = power/Q(2*k+1)
        total += term if k % 2 == 0 else -term
        power *= x*x
    next_term = power/Q(2*terms+1)
    return (total, total+next_term) if terms % 2 == 0 else (total-next_term, total)


def _sqrt_bounds(x: Q, scale: int = 10**30) -> tuple[Q, Q]:
    """Exact rational lower/upper bounds for sqrt(x)."""
    if x < 0:
        raise ValueError("square root argument must be nonnegative")
    from math import isqrt
    n = (x.numerator*scale*scale)//x.denominator
    floor = isqrt(n)
    return Q(floor, scale), Q(floor+1, scale)


def _delta_bounds(y: Q) -> tuple[Q, Q]:
    """Enclose alpha(y)-alpha(3)=2*(atan(3/4)-atan(y/4))."""
    a3 = _atan_bounds(Q(3,4))
    ay = _atan_bounds(y/4)
    return 2*(a3[0]-ay[1]), 2*(a3[1]-ay[0])


def _tangent_bounds(y: Q, bending_stiffness: Q = Q(1,10)) -> tuple[Q, Q]:
    s = 16+y*y
    length_lo, length_hi = _sqrt_bounds(s)
    axial_lo = Q(2,5)*(y*y/s+16*(length_lo-5)/(length_lo**3))
    axial_hi = Q(2,5)*(y*y/s+16*(length_hi-5)/(length_hi**3))
    delta_lo, delta_hi = _delta_bounds(y)
    ap, app = -8/s, 16*y/(s*s)
    return (
        axial_lo+bending_stiffness*(ap*ap+delta_lo*app),
        axial_hi+bending_stiffness*(ap*ap+delta_hi*app),
    )


def fold_certificate() -> dict:
    """Rationally certify a simple fold in the stated rational y-bracket."""
    y_lo, y_hi = Q(135925,100000), Q(135926,100000)
    k_left = _tangent_bounds(y_lo)
    k_right = _tangent_bounds(y_hi)
    assert k_left[1] < 0 < k_right[0]

    # On [1.35,1.36], L<4.23, |alpha'|<0.45,
    # 0<alpha''<0.07, alpha''' > 0 and delta > 0.
    axial_kprime_lower = Q(96)*Q(135,100)/Q(423,100)**5
    bending_negative_bound = Q(1,10)*3*Q(45,100)*Q(7,100)
    kprime_lower = axial_kprime_lower-bending_negative_bound
    assert kprime_lower > Q(8,100)

    # Enclose P(y*) over the complete y-bracket using monotonic component bounds.
    l_lo = _sqrt_bounds(16+y_lo*y_lo)[0]
    l_hi = _sqrt_bounds(16+y_hi*y_hi)[1]
    delta_lo = _delta_bounds(y_hi)[0]
    delta_hi = _delta_bounds(y_lo)[1]
    axial_lo = Q(2,5)*y_lo*(5/l_hi-1)
    axial_hi = Q(2,5)*y_hi*(5/l_lo-1)
    bend_lo = Q(1,10)*delta_lo*8/(16+y_hi*y_hi)
    bend_hi = Q(1,10)*delta_hi*8/(16+y_lo*y_lo)
    p_lo, p_hi = axial_lo+bend_lo, axial_hi+bend_hi
    assert Q(12810,100000) < p_lo < p_hi < Q(12812,100000)

    return {
        "y_lower": y_lo, "y_upper": y_hi,
        "tangent_left_upper": k_left[1],
        "tangent_right_lower": k_right[0],
        "tangent_derivative_lower_bound": kprime_lower,
        "load_lower": p_lo, "load_upper": p_hi,
        "F_P": Q(1), "simple_fold": True,
    }
