# Physical Observability Obstruction for Path Decompositions

**Research ID:** USFO-PATH-PHYSOBS-001  
**Status:** Finite-sample logical audit; no physical sensor experiment or calibrated structural model.

## 1. Obstruction theorem

Let D be the admissible path-ensemble set, A:D→T the transfer map, and S:D→X the complete physical-state map accessible to a sensor class. A deterministic sensor has the form h:X→Y, with measurement m=h∘S.

If two decompositions satisfy

A(Q1)=A(Q2), and S(Q1)=S(Q2),

then m(Q1)=h(S(Q1))=h(S(Q2))=m(Q2), for every deterministic sensor h of that state. If this holds for every pair in each transfer fiber, no number of sensors reading that same physical state can identify the path decomposition.

This is intrinsic non-observability relative to the declared state map, not merely an undersized sensor library.

## 2. Merge–split implication

For x(λ)=(λ,1−λ,1−λ,λ), 0≤λ≤1, all edge transfers are identical. If the different decompositions represent the same stress, displacement, and strain fields, then interface resultants, strain gauges, displacement probes, and every other deterministic sensor of those fields are also identical. The parameter λ cannot be recovered because it is not an independently varying physical state variable in that model.

The code does not assume this premise. The caller supplies physical-state signatures and sensor outputs; the audit checks their consistency and the conclusion supported by those maps.

## 3. Outcomes

- INTRINSICALLY_UNOBSERVABLE: every transfer-equivalent pair has the same declared physical state, and sensor models are consistent with deterministic state readouts.
- PHYSICAL_SENSOR_LIBRARY_IDENTIFIES: the supplied sensor library separates every transfer-equivalent pair.
- PHYSICAL_STATE_VARIES_BUT_LIBRARY_INSUFFICIENT: physical state varies within a transfer fiber, but the supplied sensors do not fully separate it.
- INCONSISTENT_SENSOR_MODEL: a purported deterministic sensor gives different readings for the same declared state.
- ALREADY_IDENTIFIED_BY_TRANSFER: transfer observations already distinguish all supplied ensembles.

These are finite-sample outcomes, not general continuum proofs.

## 4. Measurement admissibility

A path-coordinate readout such as x1 is not a physical sensor merely because it resolves the matrix kernel. A sensor must be independently derived from a physical state variable, interface quantity, constitutive response, or calibrated instrument model.

If an additional observable varies with λ, it must be shown that the variation is physically real rather than a convention for decomposing the same transfer field. Otherwise it cannot establish physical identifiability.

## 5. Implementation and limitations

- examples/physical_observability.py: finite audit of transfer fibers, physical-state signatures, deterministic sensor consistency, and sensor separation.
- tests/test_physical_observability.py: intrinsic-obstruction, inconsistent-sensor, and abstract positive-control tests.
- Run: python -m unittest discover -s tests -v

The positive control is abstract and is not evidence that the merge–split structure has an additional physical state variable. The intrinsic-observability result is conditional on the supplied physical-state map being complete for the sensor class. No FE model, physical experiment, sensor calibration, continuum convergence, or structural-safety claim is included.

## 6. Research consequence

Do not present the merge–split example as a sensor-placement problem unless a mechanically meaningful, independently varying observable is identified. If all physical fields are fixed across the decomposition fiber, the correct output is an equivalence class of path ensembles, not a selected true path pairing.
