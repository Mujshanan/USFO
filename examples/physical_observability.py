"""Finite-sample physical-observability obstruction audit."""
from itertools import combinations
from path_identifiability import linear_observation


def audit_physical_observability(admissible_ensembles, transfer_matrix,
                                 physical_states, sensor_observations):
    """Audit sensors as deterministic functions of declared physical state.

    This is a finite-sample audit, not a sensor calibration or continuum proof.
    """
    n = len(admissible_ensembles)
    if len(physical_states) != n:
        raise ValueError("One physical-state signature is required per ensemble.")
    if any(len(v) != n for v in sensor_observations.values()):
        raise ValueError("Each sensor needs one output per ensemble.")

    transfers = [tuple(linear_observation(transfer_matrix, q))
                 for q in admissible_ensembles]
    pairs = [(i, j) for i, j in combinations(range(n), 2)
             if transfers[i] == transfers[j]]
    if not pairs:
        return {"status": "ALREADY_IDENTIFIED_BY_TRANSFER",
                "ambiguous_pair_count": 0,
                "physical_state_constant_on_transfer_fibers": True,
                "sensor_library_resolves": True,
                "sensor_model_consistent": True}

    varying = [(i, j) for i, j in pairs
               if physical_states[i] != physical_states[j]]
    inconsistent = [
        (name, i, j)
        for name, values in sensor_observations.items()
        for i, j in combinations(range(n), 2)
        if physical_states[i] == physical_states[j] and values[i] != values[j]
    ]
    unresolved = [
        (i, j) for i, j in pairs
        if not any(values[i] != values[j]
                   for values in sensor_observations.values())
    ]
    separated = [pair for pair in pairs if pair not in unresolved]

    if inconsistent:
        status = "INCONSISTENT_SENSOR_MODEL"
    elif not varying:
        status = "INTRINSICALLY_UNOBSERVABLE"
    elif not unresolved:
        status = "PHYSICAL_SENSOR_LIBRARY_IDENTIFIES"
    else:
        status = "PHYSICAL_STATE_VARIES_BUT_LIBRARY_INSUFFICIENT"

    return {
        "status": status,
        "ambiguous_pair_count": len(pairs),
        "same_physical_state_pair_count": len(pairs) - len(varying),
        "varying_physical_state_pair_count": len(varying),
        "physical_state_constant_on_transfer_fibers": not varying,
        "sensor_library_resolves": not unresolved and not inconsistent,
        "sensor_model_consistent": not inconsistent,
        "separated_pairs": separated,
        "unresolved_pairs": unresolved,
        "inconsistent_sensor_pairs": inconsistent,
    }
