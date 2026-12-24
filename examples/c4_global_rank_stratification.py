"""Domain validation and exact pointwise checks for planar C4 placements."""
from fractions import Fraction

from general_framework_rank_stratification import classify_framework

C4_EDGES = [[0, 1], [1, 2], [2, 3], [3, 0]]


def validate_c4_placement(points):
    """Return exact rational coordinates after enforcing the declared open domain U."""
    if len(points) != 4:
        raise ValueError("exactly four labeled vertices are required")
    if any(len(point) != 2 for point in points):
        raise ValueError("every C4 vertex must have two coordinates")
    normalized = tuple(tuple(Fraction(str(value)) for value in point)
                       for point in points)
    if any(normalized[i] == normalized[(i + 1) % 4] for i in range(4)):
        raise ValueError("adjacent cycle vertices must be distinct in domain U")
    return normalized


def classify_c4_placement(points):
    """Validate domain membership, then compute exact pointwise rigidity rank."""
    normalized = validate_c4_placement(points)
    return classify_framework(4, C4_EDGES, normalized)
