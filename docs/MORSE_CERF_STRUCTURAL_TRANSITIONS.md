# Morse–Cerf transitions and level-set topology in structural form spaces

## Status and purpose

This document adds a transition-theory layer to USFO. It synthesizes established Morse theory, Cerf theory, stratified Morse theory and level-set topology optimization. The synthesis is an architectural proposal for structural models; it is not a claim that these mathematical theories already provide a universal theory of structural mechanics.

## 1. Three different spaces must not be conflated

A structural design problem can involve at least three spaces:

1. **Design-domain topology**: the material region \(\Omega_\lambda\subset D\), its boundary and its connected components/holes as a design parameter \(\lambda\) changes.
2. **Structural realization space**: the admissible state set \(M_\theta=\{z:F(z,\theta)=0,\ g(z,\theta)\geq0\}\) for a fixed structural context \(\theta\).
3. **Mechanical state/response space**: equilibria, internal forces, displacements, stability states and failure states associated with a design and context.

A topological change in \(\Omega_\lambda\) does not by itself imply a topological change in \(M_\theta\), and neither implies mechanical equivalence or safety. USFO must record maps between these spaces rather than identify them.

## 2. Morse theory: critical levels organize topology change

Let \(X\) be a smooth finite-dimensional manifold and \(f:X\to\mathbb R\) a smooth function. A point \(x\) is critical when \(df_x=0\). It is nondegenerate when the Hessian is nonsingular; its Morse index is the number of negative eigenvalues of the Hessian.

For a Morse function, topology of sublevel sets \(X_a=\{x:f(x)\leq a\}\) changes only when a critical value is crossed. At an isolated critical point of index \(j\), the sublevel set changes by attachment of a \(j\)-handle (under the standard hypotheses). Between critical values, suitable regular sublevel sets are diffeomorphic. The precise statement requires the usual compactness/properness and boundary hypotheses; it is not a claim about arbitrary noncompact functions without control at infinity.

For an implicit design boundary, let

\[
\Omega_\lambda=\{x\in D:\phi(x,\lambda)\geq0\},\qquad
\partial\Omega_\lambda=\{x:\phi(x,\lambda)=0\}.
\]

A candidate critical event for the zero level occurs where

\[
\phi(x,\lambda)=0,\qquad \nabla_x\phi(x,\lambda)=0.
\]

If the spatial Hessian is nondegenerate, the local event is Morse-type. The Hessian index and local model constrain the possible attachment, creation, deletion, merging or splitting of components/voids. The actual event type must be computed for the chosen sign convention and domain/boundary conditions.

## 3. Cerf theory: critical events in parameterized families

Let \(f_\lambda:X\to\mathbb R\) be a smooth one-parameter family. Cerf theory studies how critical points and critical values evolve with \(\lambda\). For a generic family, ordinary Morse functions occur except at isolated parameter values with standard birth/death degeneracies; critical values may also cross. A Cerf graphic records critical values against the family parameter.

The local one-dimensional birth/death normal form can be represented, up to smooth coordinate changes and higher-order terms, by

\[
f_\lambda(x)=\frac{x^3}{3}-\lambda x.
\]

Its critical points satisfy \(x^2-\lambda=0\): none for \(\lambda<0\), one degenerate critical point at \(\lambda=0\), and two nondegenerate critical points for \(\lambda>0\). This is a canonical critical-point birth/death, not by itself a model of structural failure or a proof of a change in a structural realization fibre.

In a structural application, the family parameter may be a design variable, load parameter, material parameter, prestress, support position or optimization iteration. The family, its admissible domain and the function whose critical points are tracked must be explicitly declared.

## 4. Stratified Morse theory: critical events on singular spaces

Classical Morse theory assumes a smooth manifold (with appropriate boundary conditions). Structural realization spaces may instead be stratified: rank drops, contact branches, mechanisms, constitutive switches, symmetry-orbit changes and topology changes can produce singular or lower-dimensional strata.

A function on such a space requires stratified critical-point conditions, including behavior tangent to each stratum and normal/local data. Stratified Morse theory supplies tools for relating critical events to topology across singular strata. It must not be replaced by applying the ordinary Hessian test to an arbitrary ambient coordinate representation.

For a constraint-defined space, first identify the relevant strata and their tangent/normal data; then declare the function and its stratified criticality conditions. If the decomposition is not yet proven Whitney (or otherwise adequate for the selected theorem), the result remains a research hypothesis, not a certified stratified-Morse conclusion.

## 5. Level-set topology optimization: a computational representation

Level-set structural optimization represents a material boundary implicitly as the zero set of a scalar function. Boundary motion is often driven by shape sensitivities and a Hamilton–Jacobi evolution equation. This representation handles boundary merging and splitting naturally and avoids explicit boundary-connectivity bookkeeping.

However, not every classical Hamilton–Jacobi level-set implementation can nucleate a new hole from an initially absent feature. Hole nucleation may require topological derivatives, explicit nucleation strategies, enriched parameterizations or other mechanisms. Thus “level-set method” does not imply every possible topology change is algorithmically accessible.

Key sources:
- Wang, Wang & Guo (2003), structural topology optimization with an implicit level-set boundary.
- Dunning & Kim (2015), sequential linear programming level-set method with multiple constraints and non-level-set design variables.
- Amstutz & Andrä (2006), topological-gradient-based evolution enabling topology changes including hole nucleation.
- Deaton & Grandhi (2014), broad survey of structural and multidisciplinary continuum topology optimization.

## 6. USFO transition-event record

Every claimed transition should carry at least:

- source and target design/realization identifiers;
- ambient space and context \(\theta\);
- representation type: explicit mesh, graph, implicit level set, or constraint map;
- family parameter and its admissible interval;
- function/map whose criticality is analysed;
- critical point, critical value and Hessian/index data where applicable;
- stratum and normal data for stratified events;
- event type: regular isotopy, Morse critical-level event, Cerf birth/death, critical-value crossing, active-set switch, rank-drop event, or unresolved;
- before/after topological invariants (e.g. connected components, Betti numbers, Euler characteristic) and numerical tolerances;
- structural graph changes, material changes and element-incidence changes;
- balance, constitutive, stability and failure checks on both sides and at the event;
- transformation direction, reversibility and provenance.

A topology-event certificate and a mechanical-equivalence certificate are separate records.

## 7. Relationship to the layered constraint-manifold test

The constraint-manifold test answers whether a fixed-context admissible set is locally regular under a sufficient full-row-rank condition. Morse/Cerf theory addresses topology changes of level sets or sublevel sets of declared functions. These are complementary, not competing tests.

A failed constraint Jacobian rank test is not automatically a Morse critical point: Morse criticality concerns the derivative of a specified function restricted to a specified manifold/stratum. Likewise, a Morse critical point does not automatically imply that the constraint-defined realization space changes topology.

At a switching point, the correct analysis may require both:
1. branch-wise constraint regularity and active-set analysis; and
2. a declared stratified function with a justified stratified critical-point test.

## 8. K4 flattening: rank event without a topology event

The existing K4 family

\[
p_0=(0,0),\quad p_1=(1,0),\quad
p_2=(2,t),\quad p_3=(3,2t)
\]

has a rigidity-rank drop from 5 to 3 at \(t=0\). But the six prescribed edge lengths vary with \(t\), so this is a family of different fixed-length contexts. Moreover, the exact fixed-length fibre at the flattened value is \(\mathbb R^2\times S^1\), as documented in the K4 benchmark. Its topology is not shown to change across the family.

Therefore this K4 example is a **constraint-map rank transition**, not yet a demonstrated Morse/Cerf topology transition. It is valuable precisely because it prevents the false inference “rank drop = topology change.” A separate level-set benchmark should be used to test Morse/Cerf event detection.

## 9. Minimal analytic test cases

### 9.1 Morse critical level

Take \(\phi(x,y;\lambda)=\lambda-x^2-y^2\) on a disk large enough to contain the origin. The positive material region is a disk for \(\lambda>0\), a point at \(\lambda=0\), and empty for \(\lambda<0\). The origin is a nondegenerate spatial critical point with negative-definite Hessian for \(\phi\). This is a simple critical-level event for the chosen sign convention.

### 9.2 Cerf birth/death

Take \(f_\lambda(x)=x^3/3-\lambda x\). The critical-point equation is \(x^2=\lambda\), giving the canonical no-critical-points / degenerate / two-critical-points sequence described above.

These are analytic topology-theory fixtures, not structural designs. Structural benchmarks must add balance, constitutive behavior and verification independently.

## 10. Claim boundary

This extension establishes no universal connectedness theorem, no universal structural-form manifold, and no mechanics-preserving transformation theorem. Morse and Cerf theory classify specified functions on specified spaces under hypotheses. Level-set optimization supplies a practical implicit representation and evolution scheme. USFO's contribution is to connect these tools to context-indexed structural realizations while keeping geometric topology, constraint geometry and mechanical verification distinct.
