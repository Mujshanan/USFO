"""Member-deformable C4 truss benchmark with a consistent energy and tangent."""
from __future__ import annotations
from fractions import Fraction
from math import atan2, cos, hypot, sin, sqrt
from typing import Sequence

Matrix = list[list[float]]


def _validate(b, ka, kt):
    if not 1 < b < 3:
        raise ValueError("b must lie in (1, 3)")
    if ka <= 0 or kt <= 0:
        raise ValueError("both stiffnesses must be positive")


def reference_branch(b: float) -> tuple[float, float, float, float]:
    """Positive-height, zero-strain state (x2,y2,x3,y3)."""
    if not 1.0 < b < 3.0:
        raise ValueError("b must lie in (1, 3)")
    d = 4.0 - b
    return ((4.0 + b) / 2.0, sqrt(9.0 - d*d/4.0), b, 0.0)


def member_lengths(q: Sequence[float]) -> tuple[float, float, float]:
    x2, y2, x3, y3 = q
    return (hypot(x2-4.0, y2), hypot(x2-x3, y2-y3), hypot(x3, y3))


def potential(q: Sequence[float], b: float, ka: float = 1.0, kt: float = 1.0) -> float:
    _validate(b, ka, kt)
    l12, l23, l30 = member_lengths(q)
    phi = atan2(q[3], q[2])
    return 0.5*ka*((l12-3.0)**2+(l23-3.0)**2+(l30-b)**2) + kt*(1.0-cos(phi))


def equilibrium_residual(q: Sequence[float], b: float, ka: float = 1.0,
                         kt: float = 1.0) -> tuple[float, ...]:
    """Gradient of the total potential in (x2,y2,x3,y3)."""
    _validate(b, ka, kt)
    x2, y2, x3, y3 = q
    l12, l23, l30 = member_lengths(q)
    if min(l12, l23, l30) == 0:
        raise ValueError("member lengths must be nonzero")
    g = [0.0]*4
    f = ka*(l12-3.0)/l12
    g[0] += f*(x2-4.0); g[1] += f*y2
    f = ka*(l23-3.0)/l23
    dx, dy = x2-x3, y2-y3
    g[0] += f*dx; g[1] += f*dy
    g[2] -= f*dx; g[3] -= f*dy
    f = ka*(l30-b)/l30
    g[2] += f*x3; g[3] += f*y3
    r2 = x3*x3+y3*y3
    if r2 == 0:
        raise ValueError("input crank radius must be nonzero")
    phi = atan2(y3, x3)
    scale = kt*sin(phi)
    g[2] += scale*(-y3/r2)
    g[3] += scale*(x3/r2)
    return tuple(g)


def _add_axial_hessian(k: Matrix, i: int, j: int, first, second,
                       rest: float, stiffness: float) -> None:
    dx, dy = first[0]-second[0], first[1]-second[1]
    length = hypot(dx, dy)
    if length == 0:
        raise ValueError("member length must be nonzero")
    ux, uy = dx/length, dy/length
    a, c = stiffness*(1.0-rest/length), stiffness*rest/length
    local = ((a+c*ux*ux, c*ux*uy), (c*ux*uy, a+c*uy*uy))
    for ni, si in ((i, 1.0), (j, -1.0)):
        if ni < 0: continue
        for nj, sj in ((i, 1.0), (j, -1.0)):
            if nj < 0: continue
            for r in range(2):
                for col in range(2):
                    k[2*ni+r][2*nj+col] += si*sj*local[r][col]


def tangent_stiffness(q: Sequence[float], b: float, ka: float = 1.0,
                      kt: float = 1.0) -> Matrix:
    """Full Hessian, including axial geometric stiffness away from rest."""
    _validate(b, ka, kt)
    x2, y2, x3, y3 = q
    k = [[0.0]*4 for _ in range(4)]
    _add_axial_hessian(k, -1, 0, (4.0, 0.0), (x2, y2), 3.0, ka)
    _add_axial_hessian(k, 0, 1, (x2, y2), (x3, y3), 3.0, ka)
    _add_axial_hessian(k, 1, -1, (x3, y3), (0.0, 0.0), b, ka)
    r2 = x3*x3+y3*y3
    if r2 == 0:
        raise ValueError("input crank radius must be nonzero")
    r4 = r2*r2
    phi = atan2(y3, x3)
    gx, gy = -y3/r2, x3/r2
    hxx, hxy, hyy = 2*x3*y3/r4, (y3*y3-x3*x3)/r4, -2*x3*y3/r4
    k[2][2] += kt*(cos(phi)*gx*gx+sin(phi)*hxx)
    k[2][3] += kt*(cos(phi)*gx*gy+sin(phi)*hxy)
    k[3][2] += kt*(cos(phi)*gy*gx+sin(phi)*hxy)
    k[3][3] += kt*(cos(phi)*gy*gy+sin(phi)*hyy)
    return k


def jacobian_determinant_squared(b: Fraction | int) -> Fraction:
    """Exact det(J)^2 for the four zero-strain compatibility coordinates."""
    _validate(b, 1, 1)
    d = 4-b
    return d*d*(36-d*d)/(324*b*b)


def exact_branch_certificate(b: Fraction | int, ka: Fraction | int = 1,
                              kt: Fraction | int = 1) -> dict:
    _validate(b, ka, kt)
    det_j_sq = jacobian_determinant_squared(b)
    det_k = ka**3*kt*det_j_sq
    lower = ka**3*kt/Fraction(108, 1)
    assert det_j_sq > 0 and det_k > lower
    return {"b": b, "det_jacobian_squared": det_j_sq, "det_tangent": det_k,
            "strict_lower_bound": lower, "positive_definite": True,
            "equilibrium_regular": True, "branch": "positive-height zero-load"}
