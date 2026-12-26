> **Consolidation notice (2026-12-26):** This document is a historical architecture note, not a separate normative theory. Use [STRUCTURAL_REALIZATION_VERIFICATION.md](STRUCTURAL_REALIZATION_VERIFICATION.md) as the single core specification. Ontology, generation, classification, and connectivity material remain supporting infrastructure; universal completeness and mechanical-preservation claims are not established.

# Unified mathematical architecture for structural-form space

**Research ID:** USFO-UNIFIED-STRUCTURAL-FORM-SPACE-001  
**Version:** 0.1.0  
**Status:** proposed synthesis; conditional mathematical results; no universal-manifold or universal-connectivity claim.

## 1. Objective and claim boundary

This document consolidates the existing USFO formal model, stratified structural-form space, finite-dimensional moduli-space foundations, context-conditioned generation/verification framework, and transformation benchmarks into one layered mathematical architecture.

The target is not one smooth manifold containing every possible structure. The defensible target is a **typed, context-indexed family of realization spaces**, with mechanical solution spaces attached to each realization and a category-like system of partial transformations between them.

The architecture is universal only in its *representational ambition*: it can describe heterogeneous model classes through typed interfaces. It does not assert that every physical structure is captured by one finite-dimensional model, that all realization spaces are smooth, or that all forms are mechanically interconvertible.

## 2. Three distinct mathematical spaces

The following spaces must never be conflated.

### 2.1 Design-description space

Let \(\mathsf K\) be a collection of discrete model types. A type fixes such items as incidence schema, element/joint types, hierarchy and analysis idealization. For each \(k\in\mathsf K\), let \(D_k\) be its declared design-description domain.

The tagged design space is

\[
\mathcal D=\coprod_{k\in\mathsf K}\{k\}\times D_k.
\]

It contains descriptions and parameters. Membership in \(\mathcal D\) does not imply geometric realizability, equilibrium, constructibility or safety.

### 2.2 Geometric/physical realization space

Let \(c\in\mathcal C\) be a declared context and \(R_k(d,c)\) a realization predicate. Define

\[
\mathcal R_c=\coprod_{k\in\mathsf K}
\{(k,d):d\in D_k,\ R_k(d,c)\}.
\]

The predicate may encode geometric compatibility, nondegeneracy, connection compatibility, boundary data, fabrication restrictions or other explicitly selected conditions. The selected predicates and their units/domains must be recorded. A realization predicate is not a mechanical adequacy predicate unless it explicitly includes the relevant mechanics.

### 2.3 Mechanical state/solution space

For a realized system \(s=(k,d)\), context \(c\), and declared state variables \(z\), let

\[
\mathcal E(s,c)=\{z\in Z_{s,c}:\ F_{s,c}(z)=0,\
\quad g_{s,c}(z)\leq 0,\ h_{s,c}(z)=0\}.
\]

Here \(F=0\) denotes the selected equilibrium or governing relation; inequalities and equalities encode declared admissibility conditions. Dynamic, stochastic, history-dependent, contact and continuum models may require richer solution objects than this finite-dimensional notation. The notation is an interface, not a universal governing equation.

A design may have no equilibrium, one equilibrium, multiple branches, or a continuum of states. Stability is a property of a specified state/model/context and is not inferred from existence of a solution.

## 3. Context is a mathematical index

Use a versioned context record

\[
c=(h,z_0,\mathcal L,\mathcal B,\mathcal I,\mathcal U,\mathcal K,\mathcal R_g),
\]

where hierarchy/state, load cases, boundary conditions, analysis idealization, uncertainty, construction constraints and regulatory/design basis are explicit. The wider CC-SGV context may additionally contain function, site, performance, lifecycle and evidence requirements.

Context changes can alter realization predicates, solution sets, active constraints, mechanical regimes and response operators. Therefore the total realization family is projected to context:

\[
\pi:\mathcal R=\coprod_{c\in\mathcal C}\{c\}\times\mathcal R_c\longrightarrow\mathcal C.
\]

A statement about a structure is incomplete if its context dependence matters but is omitted.

## 4. Stratification: where manifolds are justified

### Axiom U1 — typed disjointness

Discrete model types remain explicit tags. Distinct types are not identified merely because parameter arrays have the same shape. Primary strata are pairwise disjoint; hybrid descriptions use component/coupling annotations rather than overlapping primary strata.

### Axiom U2 — declared ambient domain

Every stratification claim names the ambient realization set, context slice, predicates and parameterization. A decomposition of an undocumented subset is not a structural-form stratification theorem.

### Axiom U3 — regular-locus discipline

A smooth-manifold chart is claimed only where the defining maps have the required differentiability and constant-rank/regularity conditions. Rank drops, active-constraint changes and regime transitions are treated as candidate singular or lower-dimensional strata.

### Conditional proposition U4 — finite semialgebraic stratification

For a fixed context, suppose (i) the type index set is finite, (ii) each finite-dimensional realization set is semialgebraic, and (iii) the finite family of predicates to be respected is semialgebraic. Then the tagged realization set admits a finite Whitney (b) stratification compatible with those predicates.

This follows componentwise from the semialgebraic Whitney-stratification theorem and finite disjoint union. It proves existence of a controlled decomposition under the assumptions. It does not prove that the strata coincide with the desired engineering taxonomy, that all continuum systems are covered, or that the strata are mechanically equivalent.

### Conditional proposition U5 — regular constraint manifold

For a fixed type/context, if a realization set is locally the zero set of a \(C^r\) map \(f:U\subset\mathbb R^n\to\mathbb R^q\) and \(Df\) has constant full row rank \(q\) near the point, then the local realization set is a \(C^r\) manifold of dimension \(n-q\). If rank is deficient or inequalities change active status, this conclusion does not follow from this test.

### Context-fibration caution

Even when every fiber \(\mathcal R_c\) is stratified, the total space and projection \(\pi\) need not form a locally trivial bundle. A Thom/stratified-submersion or Hardt-semialgebraic-triviality result requires its own hypotheses. A critical context set should be defined from the failure of the selected regularity conditions, not guessed from visual changes in a diagram.

## 5. Mechanical semantics attached to realizations

For each \((s,c)\), declare a response object

\[
P_{s,c}:\mathcal U_{s,c}\rightrightarrows\mathcal Y_{s,c},
\]

where a set-valued operator is allowed for multiple equilibria, nonsmooth contact or nonunique responses. The input domain \(\mathcal U\), output space \(\mathcal Y\), state-selection rule, metrics/norms, uncertainty treatment and solver/constitutive assumptions are part of the record.

A mechanical signature may include:
- equilibrium and compatibility relations;
- admissible state and response sets;
- energy/work or dissipation relations;
- tangent operators and stability indicators;
- dominant load paths and deformation mechanisms;
- declared failure and limit-state descriptors.

No single finite signature is assumed complete for all structures. Each comparison declares which observables it uses and what it omits.

## 6. Typed partial transformations

A transformation is not merely an arrow between family labels. Define a transformation record

\[
T=(A\subseteq\mathcal R_c,\ B\subseteq\mathcal R_{c'},
\ f:A\to B,\ \phi_{in},\phi_{out},\ \varepsilon,\ H),
\]

where \(A,B\) are explicit validity domains, \(f\) maps source realizations to target realizations, \(\phi_{in/out}\) relate input/output spaces where comparison is claimed, \(\varepsilon\) records tolerances and metrics, and \(H\) records assumptions, changed facets and evidence. Transformations may change context; if so, \(c\to c'\) is explicit.

Transformation classes include:
1. parameter deformation within a fixed type/stratum;
2. topology-preserving geometric morph;
3. topology/connection surgery;
4. constitutive or material transformation;
5. mechanical regime/state transition;
6. idealization or discretization change;
7. composition/decomposition of subsystems;
8. scale transition or homogenization.

These classes are descriptive tags, not proof of validity.

### Transformation composition

If \(T_1:A\to B\) and \(T_2:C\to D\), composition is defined only on

\[
A' = \{x\in A:f_1(x)\in C\}.
\]

Then \(T_2\circ T_1:A'\to D\). Its validity domain is the restricted preimage, and its evidence/assumptions are the composed records. Information loss, tolerances and context changes accumulate; they must not be erased by composition.

A transformation is invertible only if an inverse is explicitly defined on a stated subset. Many engineering transformations (discretization, homogenization, topology surgery, idealization) are noninvertible. Thus the general structure is a category of partial maps or a typed partial-transformation system, not automatically a groupoid.

## 7. Mechanical preservation is tiered and testable

Let \(T:s\mapsto s'\). Preservation is evaluated only after defining input/output correspondences, admissible input domain \(\Omega\), output metric \(d_Y\), state matching, contexts and tolerances.

- **MP-0 — unassessed:** no demonstrated correspondence.
- **MP-1 — geometric/kinematic:** selected geometric or kinematic quantities correspond.
- **MP-2 — equilibrium/load path:** declared equilibrium and load-transfer relations correspond for specified cases.
- **MP-3 — response equivalence:** for all declared \(u\in\Omega\), matched outputs satisfy a stated error bound, e.g.
  \[
  \sup_{u\in\Omega}d_Y(\phi_{out}(P_{s,c}(u)),P_{s',c'}(\phi_{in}(u)))\leq\varepsilon.
  \]
  For set-valued responses, specify a set metric such as a Hausdorff distance and the state-matching rule.
- **MP-4 — stability/failure equivalence:** MP-3 plus explicitly scoped correspondence of stability and failure semantics over the same declared domain.

MP-3/MP-4 cannot be inferred from one load case, matching mass, similar geometry, one eigenvalue, or a visual resemblance. Numerical evidence supports only the tested domain and error model unless a theorem supplies a broader bound.

## 8. Reachability and connectedness

For context \(c\), allowed transformation library \(\mathfrak T\), and required preservation threshold \(p\), define a directed graph whose vertices are declared strata/types and whose edges are transformations with evidence meeting threshold \(p\).

Report separately:
- topological reachability in the underlying realization set;
- geometric reachability under a continuous parameter path;
- admissible reachability under construction/design constraints;
- mechanical reachability under a selected MP threshold.

These relations are not interchangeable. A path can pass through infeasible or unstable states; a valid geometric morph can alter response; a transformation can connect two forms while changing their mechanics.

Connectedness is always relative to context, transformation library, validity domain and preservation threshold. The absence of a validated edge is not proof of mathematical disconnection. A disconnection claim requires an invariant, obstruction, exhaustive graph argument or other proof appropriate to the model.

## 9. Hybrid systems and scale

A hybrid system is represented compositionally by component realizations and coupling/interface maps. A global family label is not a substitute for the component graph. Mechanical response depends on the coupling conditions; component-wise equivalence does not automatically imply system-level equivalence.

A scale/idealization transition must declare the projection/reconstruction maps, retained observables, error norm, scale range, boundary-layer assumptions and validation evidence. Homogenization is a model-specific limit or approximation theorem, not a generic permission to replace a cable net with a membrane.

## 10. Verification obligations for every claimed edge

Each edge record must contain:
1. source/target realization and stratum identifiers;
2. contexts before/after and context changes;
3. source/target model versions and changed ontology facets;
4. nonempty validity domain and domain restrictions;
5. state/input/output correspondence and selected solution branches;
6. equilibrium, compatibility and constitutive admissibility checks;
7. work/energy/dissipation correspondence where relevant;
8. response metrics, norms, tolerances and uncertainty;
9. stability and failure comparison for MP-4;
10. numerical/experimental verification and independent evidence;
11. reversibility/information-loss statement;
12. provenance, tool versions and invalidation conditions.

Unmet obligations yield proposed/unassessed status, not a preservation claim.

## 11. Benchmark programme

Use nested benchmark tiers:
- exact finite frameworks: triangle, C4 linkage, K4 flattening, rank-changing configurations;
- mechanical element transitions: beam/frame versus truss, arch versus tied arch;
- discrete/continuum transitions: cable net versus membrane, lattice versus homogenized continuum;
- stability transitions: buckling, snap-through, slackening, contact and deployment;
- hybrid assemblies: component-level versus coupled-system response.

For each benchmark compare geometry, topology, constraint rank, equilibrium branches, response operators, tangent spectra, failure modes, and transformation error. Include counterexamples and failed transitions. Use independent implementations or experimental evidence where the claim requires them.

## 12. Research hypotheses

- H1: context-indexed stratification separates discrete topology changes from continuous geometric deformation more reliably than a single flat parameterization.
- H2: rank and active-set diagnostics identify candidate singular/regime strata in finite-dimensional benchmarks.
- H3: typed transformation records reduce false mechanical-equivalence claims relative to family-label mappings.
- H4: reachability graphs become strictly more selective as the required preservation level increases from MP-1 to MP-4.
- H5: explicit component/coupling representations predict hybrid response better than a single dominant-family label.
- H6: dependency-aware evidence invalidation detects every tested material change while avoiding unnecessary recomputation.

These are falsifiable hypotheses, not established findings.

## 13. Relationship to existing USFO artifacts

This specification is a synthesis layer, not a replacement:
- `docs/FORMAL_MODEL.md` defines the six-facet structural-system representation.
- `docs/STRATIFIED_STRUCTURAL_FORM_SPACE.md` defines the original axioms and preservation levels.
- `docs/STRUCTURAL_MODULI_SPACE_FOUNDATIONS.md` supplies the conditional finite-semialgebraic existence result.
- `docs/CONTEXT_CONDITIONED_FRAMEWORK.md` defines context-conditioned generation, verification and provenance.
- `docs/STRUCTURAL_FORM_CONNECTIVITY_GRAPH.md` and its data file retain candidate edge evidence.
- Existing exact-rank and configuration-space benchmarks provide finite-dimensional test cases.

Where statements differ, the present document clarifies the separation between design descriptions, realizations and mechanical solution states; it does not silently change existing class identifiers or schema contracts.

## 14. Conclusion

The strongest defensible unified theory is a **context-indexed, typed, stratified realization architecture with attached mechanical solution spaces and a category of partial, evidence-bearing transformations**.

A single smooth universal manifold is not justified. A finite Whitney-stratified realization space is available under finite-dimensional semialgebraic assumptions. Regular loci can be manifolds under constant-rank hypotheses. Transformations can connect strata, but mechanical preservation is a separate, graded theorem/verification obligation. Universal connectedness and universal mechanical equivalence remain unproved.

## References and mathematical foundations

- Whitney, H. (1965), Tangents to an analytic variety, *Annals of Mathematics* 81(3), 496–549.
- Thom, R. (1969), Ensembles et morphismes stratifiés, *Bulletin of the AMS* 75, 240–284.
- Hardt, R. (1980), Semi-algebraic local-triviality in semi-algebraic mappings, *American Journal of Mathematics* 102(2), 291–302.
- Goresky, M. & MacPherson, R. (1988), *Stratified Morse Theory*, Springer.
- Lee, J. M. (2013), *Introduction to Smooth Manifolds*, 2nd ed., Springer.
- Deaton, J. D. & Grandhi, R. V. (2014), A survey of structural and multidisciplinary continuum topology optimization: post 2000, *Structural and Multidisciplinary Optimization* 49, 1–38.
- The repository's existing benchmark and literature records remain the source of domain-specific structural evidence; this mathematical synthesis does not independently validate them.
