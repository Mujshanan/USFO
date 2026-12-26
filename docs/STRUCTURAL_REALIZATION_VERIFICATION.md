# Context-Dependent Structural Realization and Verification

**Research ID:** USFO-CDSRV-001  
**Version:** 0.1.0  
**Status:** consolidated research specification; finite-dimensional results are conditional on each model's declared hypotheses.

## 1. The problem

Given a structural model and a context, determine:

1. which structural realizations are admissible;
2. which admissible realizations satisfy equilibrium;
3. which selected equilibria satisfy a declared stability or performance property;
4. which of these properties survive a specified transformation; and
5. where the corresponding guarantees cease to hold as context changes.

This document is the single normative mathematical core for the repository's realization, context-transition, and transformation-verification work. The ontology, generation pipeline, load-transfer tools, and individual benchmark models are supporting resources, not additional theories.

## 2. One model

Let \(C\subseteq\mathbb R^p\) be a declared context domain and \(x\in\mathbb R^n\) a finite-dimensional structural state or realization. Define

\[
\mathcal R=\{(x,c)\in X_0\times C:
g(x,c)=0,\ h(x,c)\geq0\},
\qquad
\pi:\mathcal R\to C,\quad \pi(x,c)=c.
\]

The context-specific realization fiber is

\[
\mathcal R_c=\{x:(x,c)\in\mathcal R\}.
\]

Here \(g\) contains equality constraints and \(h\) contains declared admissibility inequalities. Type tags, units, material data, boundary conditions, loads, and model idealizations are part of the model record. They are not silently inferred from geometry.

For a mechanical model, define an equilibrium relation

\[
F(x,c)=0
\]

on a declared state domain. For conservative systems, \(F\) may be the constrained first variation of a potential. Define the tangent operator from the same model,

\[
K_t(x,c)=D_xF(x,c),
\]

or use the explicitly reduced/bordered constrained operator required by the constraints. Stability claims must specify the admissible perturbation space, removed rigid modes, symmetry assumptions, and the stability convention.

This is a finite-dimensional interface. Contact, history dependence, dynamics, stochasticity, continuum/PDE models, and non-semialgebraic constitutive laws require additional state and theorem machinery; they are not covered merely by this notation.

## 3. Three distinct validity questions

### 3.1 Realization topology

The map \(\pi:\mathcal R\to C\) describes how admissible realization fibers vary with context.

Define the **topological local-triviality locus** as the set of contexts \(c\) for which no relative neighborhood \(U\) of \(c\) admits a trivialization of \(\pi^{-1}(U)\to U\) in the declared category. Its complement is the region where the realization fibers are locally homeomorphic in a projection-compatible way.

For semialgebraic \(\mathcal R\) and \(C\), Hardt's theorem supplies a finite semialgebraic partition on whose pieces the map is semialgebraically trivial. A boundary of a chosen Hardt partition is only a conservative certificate boundary: it is **not automatically** an intrinsic topology-change locus. To claim an exact transition set, prove both local triviality off the set and failure of the claimed triviality at every included point.

Call the actual local-triviality failure locus \(\Delta_{\rm top}\). A computed Hardt partition may provide a certified upper bound \(B_H\supseteq\Delta_{\rm top}\), unless minimality/equivalence of the boundary has been separately established.

### 3.2 Equilibrium regularity

For a selected equilibrium family, define the singular equilibrium set by the model's exact regularity predicate. In the unconstrained square case this is

\[
\Sigma_{\rm eq}=\{(x,c):F(x,c)=0,\ \det D_xF(x,c)=0\},
\qquad
\Delta_{\rm eq}=\operatorname{pr}_C(\Sigma_{\rm eq}).
\]

For constrained systems replace the determinant test by the declared reduced or bordered KKT regularity condition. This set detects loss of the selected implicit-function regularity; it is not automatically the complete set of global bifurcations.

### 3.3 Stability

On a selected continuous equilibrium branch, let \(K_t\) be the declared real-symmetric constrained tangent operator. Define the candidate stability-event set by projection of

\[
\Sigma_{\rm stab}=\{(x,c):F(x,c)=0,\ 0\in\operatorname{spec}K_t(x,c)\}.
\]

Denote this projection by \(\Delta_{\rm stab}^{\,0}\). A zero eigenvalue is a candidate boundary for an inertia/stability change; it need not be a sign-changing crossing. The actual stability-transition locus is where the declared stability classification is not locally constant. Report the zero-eigenvalue set as a conservative event set unless crossing/non-crossing is resolved.

Active-set and limit-state events are additional, model-specific predicates. Include them only when their functions, sign conventions, and domains are explicitly declared.

The transition analysis is therefore

\[
\Delta_{\rm candidate}
=\Delta_{\rm top}\cup\Delta_{\rm eq}
 \cup\Delta_{\rm stab}^{\,0}
 \cup\Delta_{\rm active}\cup\Delta_{\rm limit}.
\]

These components have different definitions. No equality, inclusion, or coincidence is assumed between them.

## 4. What is certified away from events

For a declared finite-dimensional model:

- On a region where \(\pi\) is locally trivial, the realization fibers have constant homeomorphism type.
- At an equilibrium where the appropriate state derivative is invertible, the implicit function theorem gives a unique local branch through that point.
- Along a continuous branch where a real-symmetric constrained tangent operator has no zero eigenvalue, its inertia is constant.
- A declared continuous active-set or limit-state function that does not vanish on a connected branch region retains its sign there.

These are separate conclusions. Local branch continuation is not global uniqueness. Constant inertia is not a complete nonlinear, dynamic, imperfection, or code-compliance assessment. A finite Hardt partition is not automatically a minimal discriminant. Unmodelled branches, regimes, constraints, and failure modes remain outside the certificate.

## 5. Property-specific transformation contracts

A structural transformation is a partial map

\[
T:A\subseteq\mathcal R_c\longrightarrow
B\subseteq\mathcal R_{c'}.
\]

Its record must declare source and target model versions, contexts, applicability domain, state correspondence, units, input/output maps, uncertainty, tolerances, assumptions, certificate references, and evidence invalidated by the transformation.

For each claimed property \(P\), state the preservation obligation explicitly:

\[
P_{\rm src}(x,c)\Longrightarrow
P_{\rm tgt}(T(x),c')
\quad\text{for every }x\in A.
\]

If equivalence rather than one-way preservation is claimed, prove the reverse implication too. If the domain is intended to apply to whole equivalence classes, require it to be saturated under the source equivalence. A quotient-level map exists only when the transformation respects the declared equivalence relations.

Use named properties, not a ladder whose levels imply one another:

- representation/provenance validity;
- geometric or kinematic correspondence;
- realization/admissibility correspondence;
- equilibrium or response correspondence;
- stability correspondence;
- declared limit-state or safety-semantics correspondence.

A certificate for one property does not establish another. In particular, geometry does not imply equilibrium; equilibrium does not imply stability; stability does not imply safety.

### Composition rule

Suppose \(T_1:A\to B\) and \(T_2:C\to D\), with \(T_1(A')\subseteq C\) on the restricted domain \(A'=\{x\in A:T_1(x)\in C\}\). If each map has a valid certificate for the **same** property \(P\), under compatible source/target definitions and assumptions, then \(T_2\circ T_1\) preserves \(P\) on \(A'\). If the properties differ, composition is not licensed unless a separate proved implication connects them.

This is a basic closure lemma, not a claim of new category theory. Its practical value depends on making compatibility, evidence invalidation, and accumulated error/uncertainty explicit.

## 6. The core non-escalation rule

The framework's governing verification rule is:

> Evidence is typed by the property, model, context, domain, and assumptions it certifies. It may not be promoted to a stronger or different property without an explicit theorem and compatible evidence.

This is a fail-closed evidence discipline. It is not, by itself, a novel mathematical theorem. The research contribution must come from precise preservation/composition conditions, useful computable certificates, and demonstrated cases where the procedure detects an invalid inference.

## 7. Minimal certificate

Every result should record:

1. model ID/version and finite-dimensional state definition;
2. context domain and parameterization;
3. realization equations and inequalities;
4. equilibrium equations and branch identifier, if applicable;
5. constrained tangent operator and stability convention, if applicable;
6. transformation and exact applicability domain, if applicable;
7. property being certified and direction of implication;
8. exact proof, rational witness, interval enclosure, or numerical diagnostic;
9. uncertainty, tolerances, solver settings, and independent checks;
10. excluded branches, regimes, modes, loads, and failure predicates;
11. status: proved, certified_for_declared_model, conditional, refuted, indeterminate, or not_assessed.

A solver success, finite sample, or visually plausible diagram is not a certificate of a global property.

## 8. Existing benchmark evidence

| Benchmark | Retained conclusion | What it does not establish |
|---|---|---|
| Fixed-length C4 \((4,3,3,2)\) | Model-specific realization-fiber stratification | General topology theorem |
| C4 family \((4,3,3,b)\), \(1<b<3\) | Two circles for \(b<2\), joined at a toggle at \(b=2\), one circle for \(b>2\); \(\Delta_{\rm top}=\{2\}\) | General equivalence of rank loss and topology change |
| Member-deformable C4 axial-truss model | Exact zero-load equilibrium branch with full \(4\times4\) tangent \(K_t=J^TWJ\succ0\) for \(1<b<3\); determinant lower bound \(\det K_t>k_a^3k_\theta/108\) | Frame bending, nonzero-load response, global elastic bifurcation analysis |
| Mechanically coupled C4 with grounded torsional spring | On the selected \(\varphi=0\) equilibrium branch, \(\Delta_{\rm eq}=\Delta_{\rm stab}=\varnothing\), while global \(\Delta_{\rm top}=\{2\}\) | Frame, axial/bending, or full-system stability |
| Axial-bending shallow arch | Nonzero-load continuation with a rationally enclosed nondegenerate fold in the declared symmetric mode | Distributed frame bending, full multi-mode stability, design safety |
| Shallow axial arch | Exact one-degree-of-freedom fold and rational enclosures | Full arch/frame stability or design safety |
| Coupled-stiffness counterexample | Positive diagonal entries do not imply positive definiteness | A new stability criterion |
| Merge–split identifiability | Equilibrium-compatible decompositions need not be uniquely identified | Unique physical load paths in general |
| Physical-observability audit | Deterministic sensors cannot distinguish physically identical measured states | Sensor performance for unmodelled sensor models |

The independent one-mode potential previously paired with the C4 family is only a separation illustration. It is not evidence about C4 stability and is excluded from the primary benchmark set.

## 9. Novelty and payoff boundary

Established mathematics already supplies semialgebraic triviality, Whitney stratification, the implicit function theorem, spectral inertia continuity, quotient-map descent, and elementary composition of property-preserving maps. Their combination under a new name is not a novelty claim.

The broad structural ontology is useful infrastructure, not the core theoretical contribution. The present repository has not established a new universal structural theory, a new general stratification theorem, a general stability criterion, or a mechanically complete transformation calculus.

The defensible research target is narrower:

1. formalize mechanically meaningful, property-indexed transformation contracts;
2. prove nontrivial sufficient conditions for preservation and composition, including constraints, branch matching, and uncertainty;
3. provide exact counterexamples to invalid certificate escalation;
4. extend the minimal rigid-link torsional-spring C4 result to a member-deformable C4/frame model with consistent constitutive energy, equilibrium, and constrained tangent operator;
5. compare the method against a baseline and quantify correctness, conservatism, and computational cost.

Until those results exist, describe this as a consolidated framework and research program, not a novel theorem.

## 10. Research priority

Stop expanding the ontology and adding disconnected toy models. Preserve the existing ontology and specialist benchmarks as supporting assets. The member-deformable axial-truss C4 supplies a full four-coordinate Hessian and exact positive-definiteness certificate. The axial-bending shallow arch now supplies nonzero-load continuation and a rationally enclosed simple fold in its declared symmetric mode. The next decisive experiment is a distributed geometrically nonlinear planar frame with axial and bending energy and a full multi-mode tangent.

## References and mathematical foundations

- Hardt (1980), “Semi-algebraic local-triviality in semi-algebraic mappings,” *American Journal of Mathematics* 102(2), 291–302.
- Thom (1969), “Ensembles et morphismes stratifiés,” *Bulletin of the AMS* 75, 240–284.
- Goresky and MacPherson (1988), *Stratified Morse Theory*.
- Lee (2013), *Introduction to Smooth Manifolds*, 2nd ed.
- Mac Lane (1971), *Categories for the Working Mathematician*.
- van den Dries (1998), *Tame Topology and O-minimal Structures*.

These references support established mathematical tools; they do not establish novelty of the proposed engineering integration.
