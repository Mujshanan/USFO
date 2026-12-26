"""A mechanically explicit planar truss realization of the merge-split flow.

The path parameter lambda is deliberately absent from the mechanical solver.
It parameterizes decompositions of fixed member-force magnitudes, not a
constitutive or kinematic degree of freedom.
"""
from math import hypot, sqrt

NODES = {
    "s": (-2.0, 0.0), "a": (-1.0, 1.0), "b": (-1.0, -1.0),
    "c": (0.0, 0.0), "d": (1.0, 1.0), "e": (1.0, -1.0),
    "t": (2.0, 0.0),
}
EDGES = (
    ("s", "a"), ("s", "b"), ("a", "c"), ("b", "c"),
    ("c", "d"), ("c", "e"), ("d", "t"), ("e", "t"),
)
SUPPORTS = ("s", "c", "t")
FREE_NODES = ("a", "b", "d", "e")
SCALE = 0.9
EA = 9.0


def path_weights(lam):
    """Four nonnegative path weights in the exact merge-split family."""
    lam = float(lam)
    if not 0.0 <= lam <= 1.0:
        raise ValueError("lambda must lie in [0, 1].")
    return (lam, 1.0 - lam, 1.0 - lam, lam)


def evaluate_equilibrium():
    """Return the declared truss equilibrium and analytic tangent stiffness.

    Current coordinates are NODES. Stress-free reference coordinates are
    SCALE*NODES. Each bar is an axial Hookean member with rigidity EA=9.
    Supports s,c,t are fixed at their current coordinates. Loads at the four
    free nodes are chosen from exact nodal balance for unit tensile force in
    every member.
    """
    current = dict(NODES)
    reference = {k: (SCALE*x, SCALE*y) for k, (x, y) in NODES.items()}
    member_data = {}
    nodal_internal = {k: [0.0, 0.0] for k in NODES}

    for i, j in EDGES:
        xi, yi = current[i]
        xj, yj = current[j]
        dx, dy = xj - xi, yj - yi
        length = hypot(dx, dy)
        l0 = hypot(reference[j][0] - reference[i][0],
                   reference[j][1] - reference[i][1])
        extension = length - l0
        axial_force = EA * extension / l0
        nx, ny = dx / length, dy / length
        member_data[(i, j)] = {
            "length": length, "rest_length": l0,
            "extension": extension, "axial_force": axial_force,
            "unit_from_i_to_j": (nx, ny),
        }
        nodal_internal[i][0] += axial_force * nx
        nodal_internal[i][1] += axial_force * ny
        nodal_internal[j][0] -= axial_force * nx
        nodal_internal[j][1] -= axial_force * ny

    # External loads cancel internal force at each unconstrained node.
    loads = {
        node: (-nodal_internal[node][0], -nodal_internal[node][1])
        for node in FREE_NODES
    }
    # Reactions cancel internal force at the prescribed support nodes.
    reactions = {
        node: (-nodal_internal[node][0], -nodal_internal[node][1])
        for node in SUPPORTS
    }

    residuals = {
        node: (nodal_internal[node][0] + loads.get(node, (0.0, 0.0))[0]
               + reactions.get(node, (0.0, 0.0))[0],
               nodal_internal[node][1] + loads.get(node, (0.0, 0.0))[1]
               + reactions.get(node, (0.0, 0.0))[1])
        for node in NODES
    }

    # Every free node joins two fixed nodes along orthogonal bars.
    # For one bar: Kt = (EA/L0) n*n^T + (N/L)(I - n*n^T).
    # Summing the two orthogonal bars gives (EA/L0 + N/L) I.
    sample = next(iter(member_data.values()))
    l0 = sample["rest_length"]
    length = sample["length"]
    force = sample["axial_force"]
    k_axial = EA / l0
    k_geometric = force / length
    tangent_eigenvalue = k_axial + k_geometric
    tangent_blocks = {
        node: ((tangent_eigenvalue, 0.0), (0.0, tangent_eigenvalue))
        for node in FREE_NODES
    }

    return {
        "current_coordinates": current,
        "reference_coordinates": reference,
        "supports": SUPPORTS,
        "free_nodes": FREE_NODES,
        "edges": EDGES,
        "members": member_data,
        "external_loads": loads,
        "support_reactions": reactions,
        "nodal_residuals": residuals,
        "tangent_blocks": tangent_blocks,
        "tangent_min_eigenvalue": tangent_eigenvalue,
        "tangent_max_eigenvalue": tangent_eigenvalue,
        "axial_rigidity": EA,
    }


def physical_sensor_library(state):
    """Example deterministic readouts derived only from the physical state."""
    member_forces = tuple(
        state["members"][edge]["axial_force"] for edge in EDGES
    )
    free_displacements = tuple(
        (state["current_coordinates"][node][0]
         - state["reference_coordinates"][node][0],
         state["current_coordinates"][node][1]
         - state["reference_coordinates"][node][1])
        for node in FREE_NODES
    )
    reactions = tuple(state["support_reactions"][node] for node in SUPPORTS)
    return {
        "member_axial_force_cells": member_forces,
        "free_node_displacement_probes": free_displacements,
        "support_reaction_cells": reactions,
    }


def physical_state_signature(state):
    """A deterministic finite signature of the declared mechanical state."""
    return (
        tuple((n, state["current_coordinates"][n]) for n in NODES),
        tuple((edge, state["members"][edge]["axial_force"]) for edge in EDGES),
        tuple((n, state["external_loads"][n]) for n in FREE_NODES),
        tuple((n, state["support_reactions"][n]) for n in SUPPORTS),
    )
