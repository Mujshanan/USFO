# Structural-form stratum connectivity graph

## Status and interpretation

This is the first **candidate connectivity graph** for the USFO stratified structural-form space. It is not a verified graph of mechanical equivalences. All ten edges are proposed operations with explicit domains and proof obligations. No edge has been validated by numerical or experimental evidence in this dataset; therefore the validated-edge count is zero and no MP-2, MP-3 or MP-4 connectivity claim is available.

## 1. Graph definition

For a declared context C, define the directed multigraph

G(C,T) = (V,E),

where V contains typed stratum representatives and E contains typed partial transformations. A graph node is not simply a name: it specifies topology, dominant mechanical regime, hierarchy level and analysis idealization. Edges are directed because transformations may be noninvertible.

The data file `data/structural_form_connectivity_graph.json` contains 11 nodes and 10 candidate edges. It includes five primary benchmark pairs plus within-stratum and state transitions.

## 2. Candidate benchmark edges

| Edge | Transformation | Expected mechanical issue | Current status |
|---|---|---|---|
| Beam → truss | Idealization/topology change | Bending/shear versus axial load paths | MP-0, unvalidated |
| Arch → tied arch | Add tie | Horizontal thrust transfer changes | MP-0, unvalidated |
| Cable net → membrane | Discrete-to-continuum | Homogenization and boundary-layer error | MP-0, unvalidated |
| Planar → spatial truss | Add out-of-plane connectivity | New stability modes | MP-0, unvalidated |
| Bending-active strip → cable | Mechanism change | Bending removed; tension-only law | MP-0, unvalidated |
| Tensegrity deployment | State transition | Prestress and tangent stiffness evolve | MP-1 candidate |
| Cable taut → slack | Regime transition | Active constraints and tangent stiffness change | MP-0, unvalidated |
| Truss geometric morph | Fixed topology, changing geometry | Forces and stability change | MP-1 candidate |
| Arch geometric morph | Fixed topology, changing geometry | Thrust line and bending change | MP-1 candidate |
| Beam section variation | Within-stratum parameter change | Stiffness and strength change | MP-1 candidate |

MP-1 does not mean response or load-path equivalence. It records only that a geometric, kinematic or identity-level correspondence is proposed. MP-0 records that no preservation level has been established.

## 3. Connectivity at different thresholds

Define E_k(C) as the subset of **validated** edges whose demonstrated preservation level is at least MP-k and whose context domains are compatible. Then

G_k(C) = (V,E_k(C)).

The graph must be recomputed for each context and threshold. A path in the candidate graph is not evidence of a path in G_k. In this initial dataset:

- candidate edges: 10;
- validated edges: 0;
- validated MP-2-or-higher edges: 0.

Thus the current evidence establishes no mechanical connectivity between distinct strata. This is an evidence statement, not a proof that the strata are intrinsically disconnected.

## 4. Validation protocol

For each edge:

1. Freeze source and target models, ontology levels and context.
2. Declare the valid input/load/state domain and correspondence maps.
3. Check equilibrium and load-transfer relations.
4. Compare displacement, internal forces/resultants and energy over multiple load cases.
5. Track mechanisms, eigenmodes, stability, limit points and failure modes.
6. Quantify error, uncertainty and tolerance; test sensitivity to mesh/model assumptions.
7. Use independent numerical implementations or experimental evidence where feasible.
8. Record negative results and restrict the validity domain accordingly.
9. Promote to validated only after independent review and reproducible evidence.

A successful single-load-case comparison cannot establish general MP-3 or MP-4 equivalence.

## 5. Research programme

Prioritize beam/truss and arch/tied-arch as discrete mechanical transitions; cable-net/membrane as a homogenization problem; planar/spatial truss as a topology/stability transition; and tensegrity deployment as a hybrid state-path problem. Test multiple load cases and boundary conditions. Determine whether any transitions preserve MP-2, whether any idealization changes admit MP-3 bounds, and which transitions necessarily fail MP-4 due to different stability or failure semantics.

## 6. Conclusion

The candidate graph makes the connectivity question computable, but it does not answer it empirically yet. The only defensible present conclusion is that ten plausible transformations have been specified and none has been demonstrated to preserve mechanical meaning at MP-2 or above. The next stage is benchmark modelling and independent validation, not adding speculative edges and calling the space connected.


## 7. Symmetry and invariant-transformation evidence

The new symmetry literature does not change the status of the ten candidate edges in the current graph. It does identify a distinct benchmark family that should be added only after its model and correspondence are explicit:

- **Symmetric averaging:** a generation operator that maps a framework toward a prescribed graph/geometric symmetry and can alter its equilibrium stress space. It is not presumed to preserve edge lengths or response.
- **Nondegenerate linear transformation of a tensegrity–origami dual pair:** a theorem-backed invariant family for self-stress, infinitesimal mechanisms and superstability under the hypotheses of Dang & Paulino (2026). This is a candidate for a specialized preservation certificate, not a generic edge between arbitrary structural-form nodes.
- **Symmetry-constrained global realization:** the Cruickshank et al. result concerns forced-symmetric uniqueness under finite point groups and stated free-action/model assumptions. It is a uniqueness property of a constrained realization fiber, not a mechanical transformation edge.
- **Non-free group actions:** La Porta & Schulze require stabilizer-aware orbit-rigidity treatment; fixed vertices cannot be represented by a free-action quotient.

The current graph remains at 10 candidate edges, 0 validated edges and 0 MP-2-or-higher edges. These papers provide mathematical tools and new benchmark targets; they do not retroactively validate existing edges.
