"""Exact context-family analysis for planar C4 linkages with lengths (4,3,3,b)."""
from fractions import Fraction

def _q(value):
    return value if isinstance(value, Fraction) else Fraction(str(value))

def classify_linkage_context(b):
    """Classify the quotient configuration fiber for 1 < b < 3 exactly."""
    b = _q(b)
    if not Fraction(1) < b < Fraction(3):
        raise ValueError("b must lie in the open context interval (1, 3)")
    if b < 2:
        return {"b": b, "fiber_type": "two_disjoint_circles", "connected_components": 2,
                "betti_0": 2, "betti_1": 2, "collinear_configurations": 0,
                "rigidity_rank_drop": False, "geometric_transition": False}
    if b == 2:
        return {"b": b, "fiber_type": "two_circles_meeting_at_one_toggle",
                "connected_components": 1, "betti_0": 1, "betti_1": 2,
                "collinear_configurations": 1, "rigidity_rank_drop": True,
                "geometric_transition": True}
    return {"b": b, "fiber_type": "one_circle", "connected_components": 1,
            "betti_0": 1, "betti_1": 1, "collinear_configurations": 0,
            "rigidity_rank_drop": False, "geometric_transition": False}

def circle_intersection_discriminant(b, cos_theta):
    """Return exact D^2 and h^2 for p3=b(cos(theta),sin(theta))."""
    b, cos_theta = _q(b), _q(cos_theta)
    if not Fraction(1) < b < Fraction(3):
        raise ValueError("b must lie in (1, 3)")
    if not Fraction(-1) <= cos_theta <= Fraction(1):
        raise ValueError("cos_theta must lie in [-1, 1]")
    d2 = Fraction(16) + b*b - 8*b*cos_theta
    h2 = Fraction(9) - d2/4
    return {"center_distance_squared": d2, "intersection_height_squared": h2,
            "intersection_state": "infeasible" if h2 < 0 else "tangent" if h2 == 0 else "two_intersections"}

def rank_transition_contexts():
    return (Fraction(2),)

def geometric_transition_contexts():
    return (Fraction(2),)

def mechanical_modal_equilibria(load_parameter):
    """Reduced potential Pi=q^4/4+(1-lambda)q^2/2; not derived from rigid-bar constraints."""
    lam = _q(load_parameter)
    if not Fraction(0) < lam < Fraction(2):
        raise ValueError("load_parameter must lie in (0, 2)")
    tangent = Fraction(1) - lam
    if lam < 1:
        central, sides = "stable", ()
    elif lam == 1:
        central, sides = "degenerate", ()
    else:
        central = "unstable"
        sides = ({"root": "-sqrt(lambda-1)", "tangent": 2*(lam-1), "stability": "stable"},
                 {"root": "+sqrt(lambda-1)", "tangent": 2*(lam-1), "stability": "stable"})
    return {"load_parameter": lam, "central_branch": {"root": "0", "tangent": tangent, "stability": central},
            "side_branches": sides, "equilibrium_singular": lam == 1, "stability_transition": lam == 1}

def combined_context_events(b, load_parameter):
    geometry, mechanics = classify_linkage_context(b), mechanical_modal_equilibria(load_parameter)
    return {"delta_top": geometry["geometric_transition"], "delta_rank": geometry["rigidity_rank_drop"],
            "delta_equilibrium": mechanics["equilibrium_singular"], "delta_stability": mechanics["stability_transition"],
            "combined_transition": geometry["geometric_transition"] or mechanics["stability_transition"]}
