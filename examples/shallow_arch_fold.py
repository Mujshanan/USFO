"""Exact reduced model and fold certificate for a symmetric two-bar shallow arch."""
from fractions import Fraction

A = Fraction(4)
H0 = Fraction(3)
L0 = Fraction(5)
EA = Fraction(1)

def _q(value):
    return value if isinstance(value, Fraction) else Fraction(str(value))

def tangent_sign_at_rational_height(y):
    y = _q(y)
    if not Fraction(0) <= y <= H0:
        raise ValueError("height must lie in [0, 3]")
    comparison = (A*A + y*y)**3 - (A*A*L0)**2
    return "negative" if comparison < 0 else "positive" if comparison > 0 else "zero"

def equilibrium_polynomial(y, load):
    y, load = _q(y), _q(load)
    return (L0*load + 2*y)**2 * (A*A + y*y) - (2*L0*y)**2

def fold_interval_certificate():
    l_lo, l_hi = Fraction(43088, 10000), Fraction(43089, 10000)
    y_lo, y_hi = Fraction(1601, 1000), Fraction(16022, 10000)
    assert l_lo**3 < A*A*L0 < l_hi**3
    assert l_lo**2 - A*A > y_lo**2
    assert l_hi**2 - A*A < y_hi**2
    p_lo = 2*y_lo*(L0-l_hi)/(L0*l_hi)
    p_hi = 2*y_hi*(L0-l_lo)/(L0*l_lo)
    assert Fraction(1027, 10000) < p_lo < p_hi < Fraction(1029, 10000)
    return {"length_lower": l_lo, "length_upper": l_hi, "height_lower": y_lo,
            "height_upper": y_hi, "load_lower": p_lo, "load_upper": p_hi}

def load_curve_root_brackets():
    load = Fraction(1, 10)
    lower = (Fraction(13681, 10000), Fraction(13682, 10000))
    upper = (Fraction(18323, 10000), Fraction(18324, 10000))
    return {"load": load, "lower_branch_bracket": lower,
            "lower_polynomial_signs": (equilibrium_polynomial(lower[0], load) > 0,
                                       equilibrium_polynomial(lower[1], load) < 0),
            "upper_branch_bracket": upper,
            "upper_polynomial_signs": (equilibrium_polynomial(upper[0], load) < 0,
                                       equilibrium_polynomial(upper[1], load) > 0)}

def fold_data():
    return {"equilibrium": "P + 2*(L-5)*y/(5*L) = 0, L=sqrt(16+y^2)",
            "potential": "(L-5)^2/5 + P*y",
            "tangent": "K=2/5*(L^3-80)/L^3",
            "fold_equations": ("L^3=80", "y^2=L^2-16", "P=2*y*(5-L)/(5*L)"),
            "fold_nondegeneracy": "F_P=1, F_yy=K_y=96*y/L^5>0",
            "fold_interval": fold_interval_certificate(),
            "root_brackets_at_P_0_1": load_curve_root_brackets()}
