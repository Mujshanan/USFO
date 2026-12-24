"""Exact planar K3 bar-joint configuration-space benchmark.

The benchmark uses rational arithmetic for rigidity-matrix rank and the
Heron discriminant. It is a kinematic ideal-bar model, not a strength,
elasticity, buckling, or code-compliance analysis.
"""
from fractions import Fraction
from math import isqrt, sqrt


def Q(value):
    """Convert integers, Fractions, or decimal floats to exact rationals."""
    if isinstance(value, Fraction):
        return value
    if isinstance(value, float):
        return Fraction(str(value))
    return Fraction(value)


def triangle_discriminant(a, b, c):
    """Return 16 * area**2; nonnegative iff positive lengths form a triangle."""
    a, b, c = map(Q, (a, b, c))
    return 2 * (a*a*b*b + b*b*c*c + c*c*a*a) - (a**4 + b**4 + c**4)


def classify_triangle(a, b, c):
    """Classify a positive side-length triple in the quotient shape space."""
    a, b, c = map(Q, (a, b, c))
    if min(a, b, c) <= 0:
        raise ValueError("Side lengths must be strictly positive.")
    delta = triangle_discriminant(a, b, c)
    if delta < 0:
        return {"admissible": False, "stratum": "outside_triangle_space",
                "discriminant": delta}
    if delta > 0:
        return {"admissible": True, "stratum": "nondegenerate_interior",
                "dimension": 3, "rigidity_rank": 3, "discriminant": delta}
    if a == b + c:
        sheet = "a_equals_b_plus_c"
    elif b == a + c:
        sheet = "b_equals_a_plus_c"
    elif c == a + b:
        sheet = "c_equals_a_plus_b"
    else:
        raise ArithmeticError("Zero discriminant did not resolve to a triangle boundary.")
    return {"admissible": True, "stratum": "degenerate_boundary",
            "boundary_sheet": sheet, "dimension": 2, "rigidity_rank": 2,
            "discriminant": delta}


def _sqrt_fraction(value):
    """Return an exact rational square root when one exists, else a float."""
    value = Q(value)
    if value < 0:
        raise ValueError("Cannot take the square root of a negative value.")
    numerator, denominator = isqrt(value.numerator), isqrt(value.denominator)
    if numerator*numerator == value.numerator and denominator*denominator == value.denominator:
        return Fraction(numerator, denominator)
    return sqrt(float(value))


def pinned_triangle_coordinates(a, b, c):
    """Gauge-fix p1=(0,0), p2=(a,0), p3=(u,v), v>=0 (reflection quotient)."""
    a, b, c = map(Q, (a, b, c))
    result = classify_triangle(a, b, c)
    if not result["admissible"]:
        raise ValueError("Side lengths do not define a planar triangle.")
    u = (a*a + b*b - c*c) / (2*a)
    v2 = b*b - u*u
    if v2 < 0:
        raise ArithmeticError("Negative squared height despite admissibility.")
    height = _sqrt_fraction(v2)
    return {"p1": (Q(0), Q(0)), "p2": (a, Q(0)),
            "p3": (u, height), "height_squared": v2,
            "height": height, "stratum": result["stratum"]}


def rigidity_matrix(points):
    """Return the 3x6 planar bar-joint rigidity matrix for K3."""
    pts = [tuple(map(Q, point)) for point in points]
    if len(pts) != 3 or any(len(point) != 2 for point in pts):
        raise ValueError("K3 requires exactly three planar points.")
    rows = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        xi, yi = pts[i]
        xj, yj = pts[j]
        row = [Q(0)] * 6
        row[2*i], row[2*i+1] = xi-xj, yi-yj
        row[2*j], row[2*j+1] = xj-xi, yj-yi
        rows.append(row)
    return rows


def exact_matrix_rank(matrix):
    """Gaussian-elimination rank over Q."""
    a = [list(map(Q, row)) for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    if any(len(row) != n for row in a):
        raise ValueError("Matrix rows must have equal length.")
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col] != 0), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [value / scale for value in a[rank]]
        for r in range(m):
            if r != rank and a[r][col] != 0:
                factor = a[r][col]
                a[r] = [x - factor*y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def benchmark(a, b, c):
    """Return shape and rigidity rank; matrix rank is exact for rational coordinates."""
    classification = classify_triangle(a, b, c)
    if not classification["admissible"]:
        return {"classification": classification, "rigidity_matrix_rank": None,
                "infinitesimal_motion_dimension": None,
                "trivial_planar_rigid_motion_dimension": 3,
                "nontrivial_infinitesimal_motion_dimension": None,
                "height_squared": None}
    shape = pinned_triangle_coordinates(a, b, c)
    points = (shape["p1"], shape["p2"], shape["p3"])
    # For rational coordinates, compute rank by exact Q elimination. For an
    # irrational height, use the proved K3 rank characterization by Delta.
    if isinstance(shape["height"], Fraction):
        rank = exact_matrix_rank(rigidity_matrix(points))
    else:
        rank = classification["rigidity_rank"]
    return {
        "classification": classification,
        "rigidity_matrix_rank": rank,
        "infinitesimal_motion_dimension": 6-rank,
        "trivial_planar_rigid_motion_dimension": 3,
        "nontrivial_infinitesimal_motion_dimension": 3-rank,
        "height_squared": shape["height_squared"],
    }
