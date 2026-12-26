"""Exact finite-dimensional path-ensemble identifiability utilities.

All algebra is performed with fractions. This module is a mathematical
benchmark, not a structural solver or a physical sensor-validation system.
"""
from fractions import Fraction
from itertools import combinations


def F(value):
    """Convert integers, strings, or Fractions to exact rational values."""
    if isinstance(value, Fraction):
        return value
    if isinstance(value, float):
        return Fraction(str(value))
    return Fraction(value)


def matrix(rows):
    return [[F(x) for x in row] for row in rows]


def _shape(A, ncols=None):
    if not A:
        return 0, (0 if ncols is None else ncols)
    width = len(A[0])
    if any(len(row) != width for row in A):
        raise ValueError("Matrix rows must have equal length.")
    if ncols is not None and width != ncols:
        raise ValueError("Unexpected matrix width.")
    return len(A), width


def rref(A, ncols=None):
    A = matrix(A)
    nrows, ncols = _shape(A, ncols)
    pivots = []
    pivot_row = 0
    for col in range(ncols):
        candidate = next((r for r in range(pivot_row, nrows)
                          if A[r][col] != 0), None)
        if candidate is None:
            continue
        A[pivot_row], A[candidate] = A[candidate], A[pivot_row]
        pivot = A[pivot_row][col]
        A[pivot_row] = [v / pivot for v in A[pivot_row]]
        for r in range(nrows):
            if r != pivot_row and A[r][col] != 0:
                factor = A[r][col]
                A[r] = [u - factor * v
                        for u, v in zip(A[r], A[pivot_row])]
        pivots.append(col)
        pivot_row += 1
        if pivot_row == nrows:
            break
    return A, pivots


def rank(A, ncols=None):
    return len(rref(A, ncols)[1])


def nullspace(A, ncols=None):
    """Return a basis as a list of column vectors."""
    A = matrix(A)
    nrows, ncols = _shape(A, ncols)
    reduced, pivots = rref(A, ncols)
    free = [j for j in range(ncols) if j not in pivots]
    basis = []
    for free_col in free:
        vector = [Fraction(0) for _ in range(ncols)]
        vector[free_col] = Fraction(1)
        for row, pivot_col in enumerate(pivots):
            vector[pivot_col] = -reduced[row][free_col]
        basis.append(vector)
    return basis


def row_basis(rows, ncols=None):
    """Return a basis for the span of row vectors."""
    reduced, _ = rref(rows, ncols)
    return [row[:] for row in reduced if any(value != 0 for value in row)]


def dot(a, b):
    if len(a) != len(b):
        raise ValueError("Vector dimensions do not match.")
    return sum((F(x) * F(y) for x, y in zip(a, b)), Fraction(0))


def matvec(A, x):
    return [dot(row, x) for row in A]


def matmul(A, B):
    if not B:
        if A and len(A[0]) != 0:
            raise ValueError("Incompatible matrix dimensions.")
        return [[] for _ in A]
    b_rows, b_cols = _shape(B)
    a_rows, a_cols = _shape(A)
    if a_cols != b_rows:
        raise ValueError("Incompatible matrix dimensions.")
    return [[sum((A[i][k] * B[k][j] for k in range(a_cols)),
                 Fraction(0))
             for j in range(b_cols)] for i in range(a_rows)]


def affine_difference_basis(admissible):
    """Basis of span(D-D), using differences from the first point."""
    points = [list(map(F, point)) for point in admissible]
    if not points:
        raise ValueError("At least one admissible ensemble is required.")
    width = len(points[0])
    if any(len(point) != width for point in points):
        raise ValueError("All ensembles must have the same dimension.")
    differences = [[x - y for x, y in zip(point, points[0])]
                   for point in points[1:]]
    return row_basis(differences, width)


def ambiguity_basis(admissible, transfer_matrix):
    """Basis for span(D-D) intersect ker(M), returned as column vectors."""
    M = matrix(transfer_matrix)
    n = len(admissible[0])
    _shape(M, n)
    V = affine_difference_basis(admissible)
    if not V:
        return []
    # Columns of MB are M applied to each basis vector of V.
    MB = [[dot(row, basis_vector) for basis_vector in V] for row in M]
    coefficient_kernel = nullspace(MB, len(V))
    return [
        [sum((V[j][i] * coeff[j] for j in range(len(V))), Fraction(0))
         for i in range(n)]
        for coeff in coefficient_kernel
    ]


def restricted_measurement_matrix(candidate_rows, ambiguity):
    """Rows of candidate measurements restricted to an ambiguity basis."""
    return [[dot(row, basis_vector) for basis_vector in ambiguity]
            for row in candidate_rows]


def identifies_admissible_set(candidate_rows, ambiguity):
    if not ambiguity:
        return True
    restricted = restricted_measurement_matrix(candidate_rows, ambiguity)
    return rank(restricted, len(ambiguity)) == len(ambiguity)


def minimum_cost_measurement_basis(candidate_rows, costs, ambiguity):
    """Greedy minimum-weight basis for a linear matroid of candidate rows."""
    if len(candidate_rows) != len(costs):
        raise ValueError("Each candidate measurement needs one cost.")
    if not ambiguity:
        return {"indices": [], "cost": Fraction(0), "rank": 0,
                "complete": True}
    restricted = restricted_measurement_matrix(candidate_rows, ambiguity)
    order = sorted(range(len(costs)), key=lambda i: (F(costs[i]), i))
    chosen = []
    chosen_rows = []
    current_rank = 0
    for index in order:
        trial = chosen_rows + [restricted[index]]
        trial_rank = rank(trial, len(ambiguity))
        if trial_rank > current_rank:
            chosen.append(index)
            chosen_rows.append(restricted[index])
            current_rank = trial_rank
        if current_rank == len(ambiguity):
            break
    return {
        "indices": chosen,
        "cost": sum((F(costs[i]) for i in chosen), Fraction(0)),
        "rank": current_rank,
        "complete": current_rank == len(ambiguity),
    }


def merge_split_benchmark():
    """Four s-to-t paths; eight edge observations; one-dimensional ambiguity."""
    paths = {
        "p1": ("s-a", "a-c", "c-d", "d-t"),
        "p2": ("s-a", "a-c", "c-e", "e-t"),
        "p3": ("s-b", "b-c", "c-d", "d-t"),
        "p4": ("s-b", "b-c", "c-e", "e-t"),
    }
    edges = ("s-a", "s-b", "a-c", "b-c", "c-d", "c-e", "d-t", "e-t")
    incidence = [
        [1, 1, 0, 0],  # s-a
        [0, 0, 1, 1],  # s-b
        [1, 1, 0, 0],  # a-c
        [0, 0, 1, 1],  # b-c
        [1, 0, 1, 0],  # c-d
        [0, 1, 0, 1],  # c-e
        [1, 0, 1, 0],  # d-t
        [0, 1, 0, 1],  # e-t
    ]
    admissible = [
        [1, 0, 0, 1],
        [0, 1, 1, 0],
        [F("1/2"), F("1/2"), F("1/2"), F("1/2")],
    ]
    return {
        "paths": paths,
        "edges": edges,
        "transfer_matrix": matrix(incidence),
        "admissible": matrix(admissible),
        "ambiguity_direction": [F(1), F(-1), F(-1), F(1)],
    }


def linear_observation(A, x):
    return matvec(matrix(A), list(map(F, x)))


def audit_finite_transformation(source_states, target_states,
                                source_transfer, target_transfer,
                                ensemble_map, transfer_map):
    """Check finite-set commutation, coverage, injectivity and pairwise equivalence."""
    source_states = [list(map(F, x)) for x in source_states]
    target_states = [list(map(F, x)) for x in target_states]
    source_transfer = matrix(source_transfer)
    target_transfer = matrix(target_transfer)
    ensemble_map = matrix(ensemble_map)
    transfer_map = matrix(transfer_map)

    images = [linear_observation(ensemble_map, q) for q in source_states]
    target_set = {tuple(q) for q in target_states}
    image_set = {tuple(q) for q in images}
    coverage = image_set == target_set
    injective = len(image_set) == len(images)

    commuting = True
    for q in source_states:
        lhs = linear_observation(target_transfer,
                                 linear_observation(ensemble_map, q))
        rhs = linear_observation(transfer_map,
                                 linear_observation(source_transfer, q))
        if lhs != rhs:
            commuting = False
            break

    equivalence_preserved = True
    for q1, q2 in combinations(source_states, 2):
        source_equal = (linear_observation(source_transfer, q1)
                        == linear_observation(source_transfer, q2))
        target_equal = (
            linear_observation(target_transfer,
                               linear_observation(ensemble_map, q1))
            == linear_observation(target_transfer,
                                  linear_observation(ensemble_map, q2))
        )
        if source_equal != target_equal:
            equivalence_preserved = False
            break

    return {
        "commuting": commuting,
        "target_coverage": coverage,
        "ensemble_map_injective": injective,
        "equivalence_preserved_on_finite_sample": equivalence_preserved,
        "source_state_count": len(source_states),
        "target_state_count": len(target_states),
        "distinct_target_images": len(image_set),
    }
