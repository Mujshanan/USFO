# Literature-to-Axiom Audit of the USFO Stratified Structural-Form Space

**Audit ID:** `USFO-LITERATURE-AXIOM-AUDIT-001`  
**Status:** targeted critical literature audit  
**Date:** 2026-12-24  
**Scope:** the twelve axioms in [Stratified Structural-Form Space](STRATIFIED_STRUCTURAL_FORM_SPACE.md).

## Executive result

The literature supports many ingredients of the proposed USFO framework: stratified spaces, hybrid discrete/continuous state models, structural equilibrium and virtual work, rigidity theory, homogenization, and verification/validation with uncertainty quantification. It does **not** establish the integrated USFO model as a universal structural-form theory.

The audit identifies five issues. One historical defect—allowing overlapping primary strata—has since been repaired in the current formalization; the remaining task is to enforce the rule and verify each concrete realization-space decomposition.

| Finding | Assessment |
|---|---|
| Facet separation | Established as a representational principle; facets remain physically coupled |
| Context-indexed semantics | Strongly supported by mechanics and classification literature |
| Hybrid composition and typed transitions | Defensible synthesis of hybrid systems, graph rewriting and structural assembly models |
| Stratification axioms | Specification-level disjointness rule repaired; concrete domain partitions and Whitney verification remain outstanding |
| Mechanical preservation | Useful hierarchy, but not yet a complete mathematical equivalence definition |
| Provenance and V&V | Strongly supported as engineering practice; USFO automation is a proposal |

## Critical findings

### CF-01 — earlier overlapping-strata rule conflicted with classical stratification

An earlier draft allowed primary strata to overlap. Standard stratifications are partitions into disjoint, locally closed pieces, with a frontier condition; Whitney stratifications add tangent/secant regularity. The current `STRATIFIED_STRUCTURAL_FORM_SPACE.md` and `STRUCTURAL_MODULI_SPACE_FOUNDATIONS.md` now require a disjoint primary partition and separate hybrid annotations. This resolves the specification-level contradiction, but concrete datasets still need to implement and verify the rule. [M1, M2, M7]

**Resolution and remaining action:** retain the disjoint-primary-strata rule in every registry and export. Store hybrid or multiple semantic labels in a separate multi-label cover, incidence relation or component-level annotation. Do not call that overlapping label system itself a stratification.

### CF-02 — stratum labels do not prove manifold structure

A tuple such as topology, mechanics regime, hierarchy and idealization does not prove that the corresponding subset is a manifold or satisfies Whitney conditions. The ambient admissible realization space, constraints, local topology and regularity assumptions must be defined. [M1, M2, M7, M8]

**Required repair:** specify the ambient space and selected class (topological, smooth, semialgebraic, analytic or other). State local finiteness, frontier and regularity conditions. Where they fail, allow more general configuration/state spaces rather than forcing a manifold claim.

### CF-03 — mechanical preservation levels need mathematical semantics

MP-1 to MP-4 are useful evidence tiers, but they are not yet universal equivalence relations. Response equivalence needs input/output spaces, maps, a declared input domain, metrics, tolerances and uncertainty treatment. [M3, M5, M11, M12]

**Required repair:** define preservation per model class. Distinguish exact isomorphism, equilibrium correspondence, bounded response error, and stability/failure equivalence. Do not infer MP-3 from agreement at one load case.

### CF-04 — isotopy is not mechanical equivalence

Thom's isotopy results give topological triviality under restrictive hypotheses, including suitable stratifications, stratified maps/submersions and properness. They do not establish preservation of equilibrium, force paths, stiffness, stability or failure. [M1, M8]

**Required repair:** keep geometric reachability, topological triviality, mechanical admissibility and response equivalence as separate predicates.

### CF-05 — the twelve axioms mix different logical categories

Some axioms are ontology conventions (A1–A3), some are state-space requirements (A4), some are mechanics conditions (A7–A9), some are transformation algebra (A6, A10, A12), and one is evidence governance (A11).

**Required repair:** organize them as layered postulates and obligations rather than presenting all twelve as the same kind of mathematical axiom.

## Axiom-by-axiom verdict

| Axiom | Verdict | Audit conclusion |
|---|---|---|
| A1 Typed realization | Supported synthesis | Sound ontology design; exact USFO tuple is proposed |
| A2 Facet separation | Established foundation | Valid as representational separation, not physical independence |
| A3 Context-indexed semantics | Established foundation | Mechanics and dominant resistance depend on declared context; some labels remain invariant |
| A4 Stratum well-formedness | Partially formalized; domain-specific verification remains | The specification requires disjoint primary strata; each realization-space partition still needs explicit predicates, frontier and appropriate regularity checks |
| A5 Hybrid compositionality | Supported synthesis | Needs explicit interfaces, compatibility and coupling operators |
| A6 Typed partial transformation | Supported synthesis | Needs formal domain, guards, maps/relations and composition semantics |
| A7 Mechanical correspondence | Under-specified | Needs response spaces, maps, metrics, tolerances and uncertainty |
| A8 Equilibrium/admissibility | Established foundation | Equilibrium, compatibility and constitutive admissibility are foundational, but not sufficient for response equivalence |
| A9 Stability/failure semantics | Established foundation | Rigidity, mechanisms, bifurcation and failure must be context-scoped and extensible |
| A10 Composition/reversibility | Supported synthesis | Define category structure before invoking category/groupoid terminology |
| A11 Provenance/verification | Established foundation | V&V/UQ strongly supports evidence discipline; USFO's provenance DAG is an implementation proposal |
| A12 No universal connectivity | Supported synthesis | Correct epistemic rule; it does not prove disconnectedness |

The machine-readable audit contains, for each axiom, the source mapping, support statement, limitation, required refinement and proof/test obligation.

## Literature foundations and what they actually establish

1. **Stratification theory.** Goresky–MacPherson and the Whitney/Thom–Mather tradition provide formal structures for singular spaces, frontier relations, regularity and controlled stratified maps. They support a stratified-space architecture, but not the claim that every structural realization space automatically admits the particular stratification USFO wants. [M1, M2, M7, M8]
2. **Structural mechanics.** Ciarlet's treatment of equilibrium and virtual work, together with constitutive theory, supports the separation of equilibrium, material law and boundary actions. It does not make these facets independent. [M3, M5]
3. **Rigidity.** Calladine's framework treatment distinguishes rigidity from mechanisms in bar-and-joint idealizations. This supports explicit topology/constraint and mechanism descriptors, while warning that a geometric graph is an idealization of a physical structure. [M4]
4. **Hybrid systems.** Hybrid automata combine discrete modes and continuous dynamics through guarded transitions. This is a strong precedent for state/regime changes, not a proof of structural mechanical equivalence across modes. [M9]
5. **Typed rewriting.** Category-theoretic graph rewriting supports typed transformations and formal composition. The structural semantics, admissibility and preservation properties still have to be supplied by USFO. [M10]
6. **Homogenization.** Discrete lattices can, under stated assumptions, admit continuum limits; recent work extends homogenization to bending-dominated metamaterials. This supports controlled idealization transitions, not blanket equivalence between cable nets and membranes or trusses and continua. [M13, M14]
7. **Verification and validation.** ASME V&V 10 and VVUQ 10.2 provide guidance for credibility, validation experiments and uncertainty in computational solid mechanics. They support independent verification and uncertainty-aware evidence, not automatic certification by an ontology status. [M11, M12]

## Required formal repairs before claiming a rigorous stratified structural space

1. Define the ambient realization/configuration space and its topology.
2. Define the admissible subset under a fixed context.
3. Enforce the disjoint primary partition in every concrete dataset; retain hybrid labels separately.
4. State local finiteness and frontier conditions; add Whitney or Thom–Mather regularity only where justified.
5. Define each stratum's dimension and local model, or explicitly mark it as non-manifold.
6. Define typed transformations as partial maps or relations with domains, guards and context maps.
7. Define mechanical signatures and preservation metrics per structural model class.
8. Include uncertainty, numerical error, experimental error and model-form discrepancy.
9. Define category composition only after identity and associativity are specified; use groupoids only for invertible transformations.
10. Separate mathematical proof, numerical verification, experimental validation and engineering/code acceptance.

## Recommended revised architecture

Use five layers:

- **L1 — Ontology:** typed realizations, facets, hierarchy and context.
- **L2 — State/configuration geometry:** ambient admissible spaces and disjoint stratifications where they exist.
- **L3 — Mechanics:** governing equations, constitutive laws, equilibrium, stability and failure semantics.
- **L4 — Transformations:** typed partial maps/relations and explicitly scoped preservation claims.
- **L5 — Evidence governance:** provenance, verification, validation, uncertainty and approval.

This layered architecture is a proposed USFO synthesis. It should not be described as a literature-established universal theorem.

## Priority research programme

1. **Continue A4 verification:** extend the finite benchmark family (e.g. pin-jointed planar trusses) and verify partition, frontier and Whitney conditions for each declared configuration space.
2. **Formalize A7:** define a response signature for linear elastic benchmark systems and a multi-load-case distance/tolerance.
3. **Test A5/A6/A10:** implement typed composition and transformations for beam/frame, cable-strut and deployable systems.
4. **Test A9:** add eigenvalue, bifurcation and imperfection-sensitive benchmarks.
5. **Test A11:** mutation-impact tests for geometry, material, load, boundary, mesh, solver and idealization changes.

## Bottom line

The most defensible claim is:

> USFO proposes a context-indexed, layered representation of structural realizations, with stratified configuration spaces where the relevant mathematical conditions hold, and typed partial transformations whose mechanical preservation is assessed against explicit observables and evidence.

The literature supports the constituent mathematics and engineering practices. It does not yet prove that all structural forms inhabit one universal stratified space, that all proposed strata are manifolds, or that all strata are connected by mechanics-preserving transformations.

## References

- M1–M14 are stable source records in [data/literature_to_axiom_audit.json](../data/literature_to_axiom_audit.json). The registry records the exact scope for which each source is used.
- This is a targeted critical audit, not a PRISMA systematic review. Full-text review remains necessary before treating every cited source as clause-level evidence.
