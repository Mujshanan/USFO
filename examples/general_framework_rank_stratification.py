"""Exact rational rigidity-matrix utilities for finite bar-joint frameworks.

This module computes pointwise rigidity ranks. It does not compute a global
Whitney stratification or certify generic rank from a finite sample.
"""
from fractions import Fraction


def _q(value):
    return Fraction(str(value))


def validate_framework(vertices, edges, points):
    if not isinstance(vertices, int) or vertices < 1:
        raise ValueError("vertices must be a positive integer")
    if len(points) != vertices:
        raise ValueError("one point is required for every vertex")
    if not points or not points[0]:
        raise ValueError("points must have positive coordinate dimension")
    dimension = len(points[0])
    if any(len(point) != dimension for point in points):
        raise ValueError("all points must have the same dimension")
    normalized = [tuple(_q(x) for x in point) for point in points]
    seen = set()
    for edge in edges:
        if len(edge) != 2:
            raise ValueError("each edge must have two endpoints")
        i, j = edge
        if not isinstance(i, int) or not isinstance(j, int):
            raise ValueError("edge endpoints must be integer vertex indices")
        if i < 0 or j < 0 or i >= vertices or j >= vertices or i == j:
            raise ValueError("edge endpoint out of range or loop detected")
        key = tuple(sorted((i, j)))
        if key in seen:
            raise ValueError("duplicate undirected edge")
        seen.add(key)
    return dimension, normalized


def rigidity_matrix(vertices, edges, points):
    dimension, points = validate_framework(vertices, edges, points)
    matrix = []
    for i, j in edges:
        row = [Fraction(0) for _ in range(vertices * dimension)]
        for k in range(dimension):
            delta = points[i][k] - points[j][k]
            row[i * dimension + k] = delta
            row[j * dimension + k] = -delta
        matrix.append(row)
    return matrix


def exact_matrix_rank(matrix):
    if not matrix:
        return 0
    rows = [[_q(value) for value in row] for row in matrix]
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("matrix rows must have equal length")
    pivot_row = 0
    for column in range(width):
        pivot = next((r for r in range(pivot_row, len(rows))
                      if rows[r][column] != 0), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        pivot_value = rows[pivot_row][column]
        rows[pivot_row] = [x / pivot_value for x in rows[pivot_row]]
        for r in range(len(rows)):
            if r == pivot_row:
                continue
            factor = rows[r][column]
            if factor:
                rows[r] = [a - factor * b
                           for a, b in zip(rows[r], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def classify_framework(vertices, edges, points):
    dimension, normalized = validate_framework(vertices, edges, points)
    matrix = rigidity_matrix(vertices, edges, normalized)
    rank = exact_matrix_rank(matrix)
    return {
        "vertices": vertices,
        "edges": len(edges),
        "ambient_dimension": dimension,
        "rigidity_rank": rank,
        "self_stress_dimension": len(edges) - rank,
        "infinitesimal_motion_dimension": vertices * dimension - rank,
        "rank_layer": f"RANK-{rank}",
        "matrix": [[str(x) for x in row] for row in matrix],
        "scope_note": (
            "Nullity includes all infinitesimal motions, including rigid-body "
            "motions; no quotient dimension is inferred."
        ),
    }
