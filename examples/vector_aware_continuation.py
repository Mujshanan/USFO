"""Optional exact pairwise-cancellation semantics for joint continuation."""
from math import hypot


def _norm(v):
    return hypot(float(v[0]), float(v[1]))


def _opposite(u, v, atol):
    scale = max(1.0, _norm(u), _norm(v))
    return _norm((u[0] + v[0], u[1] + v[1])) <= atol * scale


def _perfect_matchings(labels, vectors, atol):
    if not labels:
        return [()]
    first = labels[0]
    out = []
    for j in range(1, len(labels)):
        other = labels[j]
        if _opposite(vectors[first], vectors[other], atol):
            rest = labels[1:j] + labels[j + 1:]
            for tail in _perfect_matchings(rest, vectors, atol):
                out.append(((first, other),) + tail)
    return out


def classify_joint_continuation(force_vectors, atol=1e-10):
    """Classify exact pairwise continuation of outward member-force vectors."""
    labels = tuple(force_vectors)
    vectors = {k: tuple(map(float, force_vectors[k])) for k in labels}
    if any(len(v) != 2 for v in vectors.values()):
        raise ValueError("each force vector must have two components")
    zero = tuple(k for k, v in vectors.items() if _norm(v) <= atol)
    if zero:
        return {"status": "DEGENERATE", "pairings": (), "unpaired": zero,
                "semantics": "exact_pairwise_force_cancellation"}
    if len(labels) % 2:
        return {"status": "UNRESOLVED", "pairings": (), "unpaired": labels,
                "semantics": "exact_pairwise_force_cancellation",
                "reason": "odd_incident_member_count"}
    matchings = _perfect_matchings(labels, vectors, atol)
    canonical = tuple(sorted(
        tuple(sorted(tuple(sorted(pair)) for pair in matching))
        for matching in matchings
    ))
    status = ("UNIQUE" if len(canonical) == 1 else
              "MULTIPLE" if len(canonical) > 1 else "UNRESOLVED")
    return {
        "status": status, "pairings": canonical, "unpaired": (),
        "semantics": "exact_pairwise_force_cancellation",
        "total_joint_force": (
            sum(v[0] for v in vectors.values()),
            sum(v[1] for v in vectors.values()),
        ),
    }


def central_joint_force_vectors(state):
    """Forces exerted on c by its incident tensile members."""
    vectors = {}
    coords = state["current_coordinates"]
    for i, j in state["edges"]:
        if i == "c":
            other = j
        elif j == "c":
            other = i
        else:
            continue
        cx, cy = coords["c"]
        ox, oy = coords[other]
        length = hypot(ox - cx, oy - cy)
        force = state["members"][(i, j)]["axial_force"]
        vectors[other] = (force * (ox - cx) / length,
                          force * (oy - cy) / length)
    return vectors


def rotate_vectors(force_vectors, angle):
    from math import cos, sin
    c, s = cos(angle), sin(angle)
    return {k: (c*v[0] - s*v[1], s*v[0] + c*v[1])
            for k, v in force_vectors.items()}
