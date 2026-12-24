# Stratified space of structural forms: axioms and transformations

## Status

This is a proposed mathematical formalization for USFO, not an established universal theory or a theorem proved by the cited literature. It synthesizes the existing six-dimensional structural-system model, context-conditioned mechanics, structural-form taxonomies, and mathematical ideas from stratified spaces, configuration spaces, graph transformations, hybrid systems and model reduction.

## 1. Why not one ordinary manifold?

Structural realizations have continuous degrees of freedom (length, curvature, thickness, prestress and material parameters) and discrete degrees of freedom (incidence, connectivity, element and support types). Mechanical regimes can change at slackening, contact, yielding, buckling, snap-through, damage and deployment events. These changes can alter dimension, constraint rank or governing equations, so a single smooth manifold is not generally justified.

USFO therefore proposes a context-indexed stratified space. A stratum may be a manifold, constrained parameter space, configuration space or more general state space. Connections between strata are typed partial transformations, not presumed smooth paths.

## 2. Realization and context

Retain the USFO six-dimensional model S=(G,T,E,M,B,mechanics), and attach context C=(h,z,L,Bc,I): hierarchy level, state, load cases, boundary conditions and analysis idealization. Project context may additionally include function, site, regulation, uncertainty, construction, performance, lifecycle and evidence.

A realization is interpreted by a context-bound response operator P(S,C): X(S,C) -> Y(S,C). It may be nonlinear, history-dependent, stochastic, dynamic or constrained. No universal governing equation is assumed.

## 3. Stratified space

Let S_C be the set of admissible context-bound realizations. A primary stratum label is alpha=(tau,mu,rho,iota), where tau is topology/element-incidence class, mu is constitutive-mechanics regime, rho is hierarchy level and iota is analysis idealization. For a fixed context C, the primary strata form a **disjoint partition**:

S_C = disjoint union over alpha in A_C of S_(alpha,C).

Hybrid systems may carry multiple compatible semantic labels at component and system levels, but those labels are stored in a separate multi-label annotation/coupling structure. They do not make the primary mathematical strata overlap.

Within a fixed stratum, continuous parameters define a smooth manifold only where regularity conditions hold: stable topology, constant constraint rank, compatible constitutive regime and boundary-condition type. Singular and degenerate cases must be recorded, not forced into smooth charts. For semialgebraic realization spaces, a finite Whitney stratification is a useful target when the relevant hypotheses and construction are established; it must not be presumed for every model. The global object is a stratified space, potentially organized as a category of partial maps. A groupoid is appropriate only for invertible transformations; many engineering transformations are information-losing and noninvertible.

A finite demonstration is provided in [the planar K3 configuration-space benchmark](PLANAR_TRIANGLE_CONFIGURATION_SPACE.md): the positive triangle side-length domain has one open 3D stratum and three pairwise-disjoint 2D degenerate boundary sheets. Its rigidity-matrix rank drops from 3 to 2 at the boundary.

## 4. Axioms

1. **Typed realization.** Every realization has stable identity, ontology level, six-dimensional model, context and state. Components, systems, families, subtypes, variants and assemblies are not interchangeable.
2. **Facet separation.** Geometry, topology, elements, materials, boundary/actions and mechanics are separate facets.
3. **Context-indexed semantics.** Class membership and mechanical meaning depend on declared context, not geometry alone.
4. **Stratum well-formedness.** Primary strata are pairwise disjoint and partition the declared admissible realization space. Each has a membership predicate and parameter domain; frontier and selected regularity conditions must be established. Hybrid/multiple semantic labels are annotations, not overlapping primary strata. A smooth-manifold claim requires regularity evidence.
5. **Hybrid compositionality.** Hybrid systems retain component subsystems and coupling relations.
6. **Typed partial transformation.** Each transformation declares source/target strata, validity domain, changed facets, preserved quantities, assumptions and invertibility.
7. **Mechanical correspondence.** Preservation is claimed only relative to declared state/input/output correspondences, observables, tolerances and context.
8. **Equilibrium and admissibility.** A claimed correspondence maps equilibrium, compatibility, constitutive admissibility and relevant work/conservation relations.
9. **Stability and failure semantics.** Stability and failure modes are reported as preserved, changed, newly introduced or unassessed. Matching linear stiffness alone is insufficient.
10. **Composition and reversibility.** Transformations compose only with compatible domains/codomains. An inverse must be explicitly defined on a stated subset.
11. **Provenance and verification.** Transformations are traceable; changes trigger impact analysis and appropriate re-analysis and verification.
12. **No universal connectivity presumption.** Connectivity is a result relative to a transformation set, context and preservation standard, not an axiom.

## 5. Mechanical meaning and preservation levels

Define a context-bound mechanical signature Sigma(S,C) containing, as applicable, equilibrium relations, admissible response set, stiffness/energy, deformation mechanisms, stability/failure descriptors and selected response observables. These are descriptors, not necessarily finite-dimensional vectors.

For T:S -> S', mechanical preservation is tiered:

- **MP-0 — unassessed:** no demonstrated correspondence.
- **MP-1 — geometric/kinematic:** declared geometric or kinematic quantities correspond; no mechanical equivalence claimed.
- **MP-2 — equilibrium/load-path:** equilibrium and declared load-transfer relations correspond for stated cases.
- **MP-3 — response-equivalent:** selected response operators/observables agree within declared tolerances over a declared input domain.
- **MP-4 — stability/failure-equivalent:** MP-3 plus declared stability and failure semantics correspond over the stated domain.

A possible MP-3 condition is

sup over x in Omega of d_Y(Phi_out(P(S,C)(x)), P(S',C')(Phi_in(x))) <= epsilon,

where Omega is the declared input domain, Phi_in/out are input/output correspondences, d_Y is a response-space metric and epsilon is a stated tolerance. The condition is meaningful only when all these are specified. Agreement for one load case does not establish general equivalence.

MP-4 remains scoped to constitutive models, states, loads, boundaries, scales and failure catalogue; it is not universal equivalence.

## 6. Transformation classes

1. **Within-stratum parameter deformation:** dimensions, curvature, thickness, member sizing or material parameters change without changing stratum. Check constraint rank and regime boundaries.
2. **Topology-preserving geometric morph:** embedding changes while incidence remains fixed. Mechanics may still change through geometry, prestress or stability.
3. **Topology surgery:** members, nodes, cells, openings, ties or connections are added, removed, split or merged. Usually crosses strata and requires re-analysis.
4. **Mechanism/regime transition:** slackening, contact, yielding, buckling, snap-through, deployment or damage.
5. **Constitutive transformation:** material law, anisotropy, composite action or homogenization changes.
6. **Idealization transformation:** continuum/discrete, shell/frame or model-order transitions. Requires approximation bounds and validation.
7. **Composition/decomposition:** subsystems are aggregated or separated while retaining interfaces and coupling data.

## 7. Are strata connected?

For admissible transformation set T and context C, define a directed reachability graph G_(C,T)=(A_C,E_(C,T)). An edge alpha -> beta exists only if at least one validated partial transformation maps a nonempty subset of source stratum to target stratum. Each edge records preservation level, assumptions, validity domain, evidence and reversibility.

Distinguish:
- **Geometric reachability:** a continuous or piecewise-continuous parameter path exists.
- **Admissible reachability:** a path satisfies declared geometric, construction and design constraints.
- **Mechanical reachability:** a path or transformation sequence preserves the required mechanical signature to a declared level.

The first does not imply the second, and neither implies the third. Some strata may be connected only by transformations that change mechanical meaning. Others may be disconnected under a restricted transformation set. No universal connectedness theorem is claimed.

## 8. Illustrative judgments

| Transformation | Type | Default mechanical judgment |
|---|---|---|
| Beam section sizing | Within-stratum parameter change | Reanalyse; family may persist, response changes |
| Beam to triangulated truss | Topology/element change | MP-0; not equivalent by default |
| Arch to tied arch | Topology and thrust-path change | Horizontal thrust transfer changes |
| Cable net to membrane | Discrete-to-continuum idealization | Requires homogenization validation |
| Planar to spatial truss | Topology/stability change | New out-of-plane modes |
| Bending-active strip to cable | Mechanism change | Different dominant resistance mechanism |
| Tensegrity deployment | State transition | Identity may persist while geometry, prestress and stiffness vary |

These are transformation hypotheses, not universal classifications of every instance.

## 9. Proof obligations

Every claimed transformation must identify source/target realization and stratum IDs; contexts before/after; changed facets; validity domain; state/input/output correspondence; equilibrium and compatibility checks; constitutive and energy/work correspondence; stability/failure comparison; numerical/experimental error and tolerance; reversibility/information loss; provenance; and independent verification.

Without these, mark the transformation proposed or unassessed, never mechanics-preserving.

## 10. Falsifiable programme

- H1: within-stratum domains admit smooth charts away from identified singular/regime boundaries.
- H2: typed transformations predict mechanical discontinuities better than geometry-only descriptors.
- H3: reachability graphs differ when edges are filtered by MP-2, MP-3 and MP-4.
- H4: component signatures plus coupling relations represent hybrid response better than one dominant family label.
- H5: validated continuum/discrete transitions provide useful response bounds over limited scales and load domains.

Benchmark beam/truss, arch/tied arch, cable-net/membrane, planar/spatial truss, shell/frame idealizations and deployable tensegrity. Use multiple load cases, boundary variations and independent solver or experimental checks. Report negative and disconnected cases.

## 11. Literature relationship and conclusion

USFO's formal model separates geometry, topology, elements, materials, boundary/loading conditions and mechanics. CC-SGV adds context binding, transformation traceability and re-analysis gates. Structural taxonomies classify forms by resistance phenomena while acknowledging context-dependent and overlapping behaviour. These motivate a multi-layer, context-bound representation but do not prove these axioms or universal connectivity.

A dedicated literature review should examine Whitney stratification theory; Goresky–MacPherson stratified spaces; configuration spaces and graph rewriting; hybrid dynamical systems; equivalence and model-reduction theory; structural form-finding and stability; and homogenization of discrete/continuum systems. Applying these theories to a universal structural-form space remains a research proposal.

**Conclusion:** a stratified, context-indexed space is a plausible unifying mathematical architecture. A single smooth universal manifold is not justified. Strata can be connected by typed partial transformations, but connectivity and mechanical preservation must be demonstrated edge by edge. There is currently no basis to claim that all structural-form strata are mutually connected by mechanics-preserving transformations.
