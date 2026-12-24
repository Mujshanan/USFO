"""Exact finite-dimensional equality/inequality constraint assessment.

The regularity test is sufficient, not necessary: rank deficiency is reported
as unresolved and must not be interpreted as proof of a singular admissible set.
"""
from fractions import Fraction

from general_framework_rank_stratification import exact_matrix_rank


def _q(value):
    return Fraction(str(value))


def _matrix_rows(matrix, row_count, column_count, name):
    if len(matrix) != row_count:
        raise ValueError(f"{name} must have {row_count} rows")
    rows = [[_q(value) for value in row] for row in matrix]
    if any(len(row) != column_count for row in rows):
        raise ValueError(f"each {name} row must have {column_count} columns")
    return rows


def assess_constraints(
    state,
    equality_values,
    equality_jacobian,
    inequality_values=(),
    inequality_jacobian=(),
):
    """Assess admissibility and the full-row-rank regularity sufficient test.

    Inequalities use g(z) >= 0. A constraint is active exactly when its
    supplied residual is zero. Inputs are exact rational-compatible values.
    """
    n = len(state)
    if n < 1:
        raise ValueError("state must contain at least one variable")

    f_values = [_q(value) for value in equality_values]
    g_values = [_q(value) for value in inequality_values]
    f_jac = _matrix_rows(
        equality_jacobian, len(f_values), n, "equality_jacobian"
    )
    g_jac = _matrix_rows(
        inequality_jacobian, len(g_values), n, "inequality_jacobian"
    )

    violated_equalities = [
        i for i, value in enumerate(f_values) if value != 0
    ]
    violated_inequalities = [
        i for i, value in enumerate(g_values) if value < 0
    ]
    active_inequalities = [
        i for i, value in enumerate(g_values) if value == 0
    ]

    if violated_equalities or violated_inequalities:
        return {
            "verdict": "inadmissible",
            "admissible": False,
            "state_dimension": n,
            "violated_equalities": violated_equalities,
            "violated_inequalities": violated_inequalities,
            "active_inequalities": active_inequalities,
            "reason": "At least one equality or inequality is violated.",
        }

    active_rows = [g_jac[i] for i in active_inequalities]
    combined = f_jac + active_rows
    equality_rank = exact_matrix_rank(f_jac)
    combined_rank = exact_matrix_rank(combined)
    equality_count = len(f_values)
    active_count = len(active_inequalities)
    required_rank = equality_count + active_count
    full_row_rank = combined_rank == required_rank

    result = {
        "verdict": "regular" if full_row_rank else "unresolved",
        "admissible": True,
        "state_dimension": n,
        "equality_count": equality_count,
        "equality_rank": equality_rank,
        "active_inequality_count": active_count,
        "combined_constraint_rank": combined_rank,
        "required_combined_rank": required_rank,
        "full_row_rank": full_row_rank,
        "active_inequalities": active_inequalities,
        "criterion": (
            "The equality and active-inequality gradients are linearly "
            "independent."
            if full_row_rank else
            "The sufficient full-row-rank test fails; further local analysis "
            "is required."
        ),
    }
    if full_row_rank:
        result.update({
            "equality_manifold_dimension": n - equality_count,
            "corner_codimension": active_count,
            "active_face_dimension": n - equality_count - active_count,
        })
    else:
        result.update({
            "equality_manifold_dimension": None,
            "corner_codimension": None,
            "active_face_dimension": None,
        })
    return result
