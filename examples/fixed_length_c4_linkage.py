"""Exact checks for one fixed-length planar C4 four-bar linkage."""
from fractions import Fraction
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
from general_framework_rank_stratification import classify_framework

EDGES = [[0, 1], [1, 2], [2, 3], [3, 0]]
LENGTH_SQUARED = [16, 9, 9, 4]


def _q(value):
    return Fraction(str(value))


def intersection_state(u, v):
    """Exact circle-intersection state for rational p3=(u,v)."""
    u, v = _q(u), _q(v)
    if u * u + v * v != 4:
        raise ValueError("p3 must lie on the radius-2 circle")
    height_squared = 4 + 2 * u
    if height_squared < 0:
        return {"state": "infeasible", "height_squared": height_squared}
    if height_squared == 0:
        return {"state": "one_tangent_configuration",
                "height_squared": height_squared}
    return {"state": "two_configurations",
            "height_squared": height_squared}


def squared_cycle_lengths(points):
    if len(points) != 4 or any(len(p) != 2 for p in points):
        raise ValueError("four planar points are required")
    pts = [tuple(_q(c) for c in p) for p in points]
    return [
        sum((pts[i][k] - pts[(i + 1) % 4][k]) ** 2 for k in range(2))
        for i in range(4)
    ]


def classify_fixed_length_placement(points):
    lengths = squared_cycle_lengths(points)
    if lengths != [Fraction(x) for x in LENGTH_SQUARED]:
        raise ValueError("placement does not satisfy fixed C4 edge lengths (4,3,3,2)")
    return classify_framework(4, EDGES, points)


def noncollinear_sample():
    """Numerical algebraic sample with p3=(0,2), on the two-circle intersection."""
    root5 = math.sqrt(5.0)
    p2 = (2.0 - 2.0 / root5, 1.0 - 4.0 / root5)
    return [(0.0, 0.0), (4.0, 0.0), p2, (0.0, 2.0)]
