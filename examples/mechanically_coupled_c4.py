"""Minimal mechanically coupled C4 linkage with a grounded torsional spring.

The rigid-link realization family is (4, 3, 3, b), 1 < b < 3.
The input crank angle phi is the generalized coordinate. A torsional spring
at the grounded input pivot has periodic potential k * (1 - cos(phi)).
This is a deliberately minimal mechanism model, not a frame or bar-bending model.
"""
from __future__ import annotations

from fractions import Fraction
from math import cos, sin
from typing import Union

Rational = Union[int, Fraction]


def _validate_b(b: Rational) -> None:
    if not (1 < b < 3):
        raise ValueError("b must lie in the open interval (1, 3)")


def center_distance_squared(b: Rational, cos_phi: Rational) -> Rational:
    """Squared distance between the circle centers p1=(4,0), p3=b(cos phi,sin phi)."""
    _validate_b(b)
    if not -1 <= cos_phi <= 1:
        raise ValueError("cos_phi must lie in [-1, 1]")
    return 16 + b * b - 8 * b * cos_phi


def feasibility_margin(b: Rational, cos_phi: Rational) -> Rational:
    """Nonnegative exactly when the radius-3 circles intersect."""
    return 36 - center_distance_squared(b, cos_phi)


def topology_transition_parameter() -> Fraction:
    """The unique transition in this declared family."""
    return Fraction(2, 1)


def torsional_energy(phi: float, stiffness: float = 1.0) -> float:
    if stiffness <= 0:
        raise ValueError("stiffness must be positive")
    return stiffness * (1.0 - cos(phi))


def equilibrium_residual(phi: float, stiffness: float = 1.0) -> float:
    if stiffness <= 0:
        raise ValueError("stiffness must be positive")
    return stiffness * sin(phi)


def tangent_stiffness(phi: float, stiffness: float = 1.0) -> float:
    if stiffness <= 0:
        raise ValueError("stiffness must be positive")
    return stiffness * cos(phi)


def stable_branch_certificate(b: Rational, stiffness: Rational = 1) -> dict:
    """Exact certificate for the phi=0 branch over 1 < b < 3."""
    _validate_b(b)
    if stiffness <= 0:
        raise ValueError("stiffness must be positive")
    margin = feasibility_margin(b, Fraction(1, 1))
    assert margin > 0
    return {
        "b": b,
        "phi": Fraction(0, 1),
        "circle_intersection_margin": margin,
        "equilibrium_residual": Fraction(0, 1),
        "tangent_stiffness": stiffness,
        "equilibrium_regular": True,
        "strictly_stable_in_reduced_mode": True,
    }


def toggle_branch_status(b: Rational) -> str:
    """Exact feasibility status of phi=pi."""
    _validate_b(b)
    margin = feasibility_margin(b, Fraction(-1, 1))
    if margin > 0:
        return "interior_feasible"
    if margin == 0:
        return "toggle_boundary"
    return "infeasible"
