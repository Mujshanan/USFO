"""Set-valued joint force-group decomposition by minimal balanced subsets."""
from itertools import combinations
from math import hypot, isfinite


def _norm(v):
    """Euclidean norm for force or wrench vectors of any supported size."""
    return hypot(*(float(x) for x in v))


def _sum(vectors, indices):
    dimension = len(vectors[0])
    return tuple(sum(vectors[i][k] for i in indices)
                 for k in range(dimension))


def _balanced(vectors, indices, atol):
    scale = max(1.0, sum(_norm(vectors[i]) for i in indices))
    return _norm(_sum(vectors, indices)) <= atol * scale


def _minimal_balanced_subsets(vectors, atol, max_ports):
    n = len(vectors)
    if n > max_ports:
        return None
    balanced = []
    for size in range(1, n + 1):
        for subset in combinations(range(n), size):
            if _balanced(vectors, subset, atol):
                s = set(subset)
                if not any(set(block).issubset(s) for block in balanced):
                    balanced.append(subset)
    return balanced


def _exact_covers(n, blocks, max_partitions):
    by_port = {i: [] for i in range(n)}
    for block in blocks:
        mask = sum(1 << i for i in block)
        for i in block:
            by_port[i].append((block, mask))
    covers = []
    truncated = False

    def visit(remaining, chosen):
        nonlocal truncated
        if truncated:
            return
        if remaining == 0:
            if len(covers) >= max_partitions:
                truncated = True
                return
            covers.append(tuple(chosen))
            return
        bit = remaining & -remaining
        first = bit.bit_length() - 1
        for block, mask in by_port[first]:
            if mask & remaining == mask:
                visit(remaining ^ mask, chosen + [block])
                if truncated:
                    return

    visit((1 << n) - 1, [])
    return covers, truncated


def joint_transfer_relation(force_ports, external_force=None,
                            atol=1e-10, max_ports=16,
                            max_partitions=10000):
    """Enumerate partitions into inclusion-minimal balanced force groups.

    force_ports maps labels to equal-dimensional force vectors or wrenches
    exerted on the joint. Use 2 components for planar force-only balance,
    3 components for planar (Fx,Fy,Mz) wrench balance, or 6 components for
    spatial (Fx,Fy,Fz,Mx,My,Mz) wrench balance, all about one common origin.
    A nonzero external_force/wrench is appended as a separate port. The
    total resultant must vanish. This is an equilibrium-only grouping.
    """
    if not force_ports:
        raise ValueError("at least one force port is required")
    if "@external" in force_ports:
        raise ValueError("'@external' is reserved for the external-force port")
    if not isfinite(atol) or atol <= 0:
        raise ValueError("atol must be finite and positive")
    if not isinstance(max_ports, int) or max_ports < 1:
        raise ValueError("max_ports must be a positive integer")
    if not isinstance(max_partitions, int) or max_partitions < 1:
        raise ValueError("max_partitions must be a positive integer")
    labels = list(force_ports)
    vectors = [tuple(map(float, force_ports[k])) for k in labels]
    dimension = len(vectors[0])
    if dimension < 2 or any(len(v) != dimension or
                            not all(isfinite(x) for x in v)
                            for v in vectors):
        raise ValueError("all ports must have the same dimension >= 2 and finite components")
    ext = (tuple(0.0 for _ in range(dimension)) if external_force is None
           else tuple(map(float, external_force)))
    if len(ext) != dimension or not all(isfinite(x) for x in ext):
        raise ValueError("external_force must match port dimension and be finite")
    if _norm(ext) > atol:
        labels.append("@external")
        vectors.append(ext)

    total = tuple(sum(v[k] for v in vectors) for k in range(dimension))
    scale = max(1.0, sum(_norm(v) for v in vectors))
    if _norm(total) > atol * scale:
        return {"status": "INFEASIBLE", "partitions": (),
                "total_resultant": total, "port_labels": tuple(labels),
                "semantics": "minimal_balanced_force_groups"}

    zero = tuple(labels[i] for i, v in enumerate(vectors) if _norm(v) <= atol)
    if zero:
        return {"status": "UNRESOLVED", "partitions": (),
                "total_resultant": total, "port_labels": tuple(labels),
                "degenerate_zero_force_ports": zero,
                "reason": "zero_force_port_requires_separate_semantics",
                "semantics": "minimal_balanced_force_groups"}

    blocks = _minimal_balanced_subsets(vectors, atol, max_ports)
    if blocks is None:
        return {"status": "UNRESOLVED", "partitions": (),
                "total_resultant": total, "port_labels": tuple(labels),
                "reason": "max_ports_exceeded",
                "semantics": "minimal_balanced_force_groups"}
    covers, truncated = _exact_covers(len(labels), blocks, max_partitions)
    named = tuple(tuple(tuple(labels[i] for i in block) for block in cover)
                  for cover in covers)
    if truncated:
        status, reason = "UNRESOLVED", "max_partitions_exceeded"
    elif not named:
        status, reason = "UNRESOLVED", "no_minimal_balanced_partition_found"
    elif len(named) == 1:
        status, reason = "UNIQUE", None
    else:
        status, reason = "MULTIPLE", None
    return {"status": status, "partitions": named,
            "total_resultant": total, "port_labels": tuple(labels),
            "minimal_balanced_block_count": len(blocks), "reason": reason,
            "semantics": "minimal_balanced_force_groups"}


def central_joint_ports(state):
    """Outward member forces exerted on central joint c."""
    from math import hypot
    coords = state["current_coordinates"]
    ports = {}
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
        ports[other] = (force * (ox - cx) / length,
                        force * (oy - cy) / length)
    return ports
