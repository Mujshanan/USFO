"""Exact rational toy family for USFO structural transition set theorem."""

from fractions import Fraction


def as_fraction(value):
    return value if isinstance(value, Fraction) else Fraction(value)


def evaluate_context(c):
    """Return exact realization and mechanical diagnostics for -2 < c < 2."""
    c = as_fraction(c)
    if not Fraction(-2) < c < Fraction(2):
        raise ValueError("context must lie in (-2, 2)")

    fiber_cardinality = 0 if c < 0 else (1 if c == 0 else 2)
    z = c
    equilibrium_jacobian = Fraction(1)
    tangent = Fraction(1) - c * c
    active = z + Fraction(1)
    limit_state = z - Fraction(1)

    return {
        "context": c,
        "fiber_cardinality": fiber_cardinality,
        "equilibrium": z,
        "equilibrium_jacobian": equilibrium_jacobian,
        "tangent": tangent,
        "tangent_inertia": (
            "positive" if tangent > 0 else "negative" if tangent < 0 else "singular"
        ),
        "active_function": active,
        "active_sign": "positive" if active > 0 else "negative" if active < 0 else "zero",
        "limit_state": limit_state,
        "limit_state_sign": (
            "positive" if limit_state > 0
            else "negative" if limit_state < 0
            else "zero"
        ),
    }


def exact_transition_sets():
    return {
        "delta_top": (Fraction(0),),
        "delta_equilibrium": (),
        "delta_stability": (Fraction(-1), Fraction(1)),
        "delta_active": (Fraction(-1),),
        "delta_failure": (Fraction(1),),
    }
