# Structural Transition Set Theorem

**Research ID:** USFO-STRUCTURAL-TRANSITION-SET-001  
**Version:** 0.1.0  
**Status:** conditional theorem schema; model-specific transition sets remain to be computed.

## 1. Purpose and claim boundary

The Context-Transition Theorem (CT-1–CT-4) gives separate sufficient conditions for (i) local stratified triviality of realization fibers, (ii) continuation of a selected equilibrium branch, and (iii) persistence of a specified tangent-operator stability property. This document defines a common transition set in context space and states what is constant on its complement.

The theorem is conditional on a declared finite-dimensional model. It does not assert a universal transition set for all structures, all constitutive laws, or continuum models.

## 2. Model and notation

Let \(C\subset\mathbb R^p\) be a semialgebraic context domain, with a finite decomposition into connected semialgebraic components. Let \(X\subset\mathbb R^n\times C\) be a semialgebraic realization set and let
\[
\pi:X\to C,\qquad \pi(x,c)=c
\]
be the context projection. Write \(X_c=\pi^{-1}(c)\).

Fix a finite semialgebraic cell decomposition \(\mathcal P=\{P_i\}\) of \(C\) refining a Hardt triviality partition for \(\pi\). Each \(P_i\) is connected and the restricted map over it is semialgebraically trivial. The decomposition is part of the certificate; it is not canonical or necessarily minimal.

For a mechanical model, let equilibria be described by
\[
F(z,c)=0,
\]
on a declared state domain, with \(F\) continuously differentiable on each fixed mechanical regime. Let \(K_t(z,c)\) be the declared real-symmetric tangent operator on the selected branch. Let \(h_j(z,c)\) be the signed active-set functions and \(g_k(z,c)\) the declared limit-state functions. These objects and their domains are model data, not universal USFO primitives.

## 3. Definition of the transition set

### 3.1 Topological part

Define
\[
\Delta_{\mathrm{top}}
=
C\setminus\bigcup_{\dim P_i=d_\alpha}P_i,
\]
where \(d_\alpha\) is the dimension of the connected component \(C_\alpha\) containing \(P_i\). Thus the union removes the lower-dimensional partition pieces and retains the relative full-dimensional connected cells. If \(C\) is a pure \(d\)-dimensional domain, this is simply the complement of the union of the \(d\)-dimensional cells.

This definition is deliberately partition-relative. It is a certified triviality-boundary set, not an intrinsic or minimal geometric discriminant. Different valid Hardt refinements can produce different \(\Delta_{\mathrm{top}}\).

For smooth Whitney-stratified models, a more geometric candidate set is the union of stratified critical values and any separately established nonproperness/escape values. That candidate can replace or refine the Hardt boundary only after the relevant Thom isotopy hypotheses are verified.

### 3.2 Equilibrium regularity part

On the declared equilibrium domain, define the singular equilibrium set
\[
\Sigma_{\mathrm{eq}}
=
\{(z,c):F(z,c)=0,\ \det D_zF(z,c)=0\}.
\]
Its context projection is
\[
\Delta_{\mathrm{eq}}=\operatorname{pr}_C(\Sigma_{\mathrm{eq}}).
\]
For constrained systems, \(\det D_zF\ne0\) is replaced by the exact model-specific regularity condition for the reduced or bordered KKT system. This definition detects loss of the chosen implicit-function regularity; it does not classify every possible global bifurcation.

### 3.3 Mechanical event part

On the selected equilibrium branch (or on a declared collection of branches), define:
\[
\Delta_{\mathrm{stab}}
=\{c:\det K_t(c)=0\},
\]
for the specified fixed-dimensional reduced symmetric tangent operator and stability convention;
\[
\Delta_{\mathrm{active}}
=\{c:h_j(z(c),c)=0\text{ for at least one declared }j\};
\]
and
\[
\Delta_{\mathrm{fail}}
=\{c:g_k(z(c),c)=0\text{ for at least one declared }k\}.
\]
Set
\[
\Delta_{\mathrm{mech}}
=\Delta_{\mathrm{stab}}\cup
\Delta_{\mathrm{active}}\cup
\Delta_{\mathrm{fail}}.
\]
Only declared active-set and limit-state functions are included. A code check, fatigue rule, dynamic criterion, or other failure semantics not encoded by the \(g_k\) is outside this set.

### 3.4 Combined set

The USFO structural transition set for the declared model, partition, branch family, operator, and limit-state library is
\[
\boxed{\Delta_{\mathrm{USFO}}
=\Delta_{\mathrm{top}}\cup\Delta_{\mathrm{eq}}\cup\Delta_{\mathrm{mech}}.}
\]
It is a model-scoped subset of \(C\). The notation does not imply that its components coincide, have equal codimension, or are all nonempty.

## 4. Theorem

**Theorem STS-1 (piecewise constancy away from the structural transition set).**

Assume:

1. \(C\) and \(X\) are semialgebraic and \(\pi:X\to C\) is semialgebraic.
2. \(\mathcal P\) is a finite connected semialgebraic refinement of a Hardt triviality partition for \(\pi\).
3. The equilibrium equations and their declared regularity conditions are \(C^1\) on each fixed mechanical regime. The projected singular set \(\Delta_{\mathrm{eq}}\) is included in \(\Delta_{\mathrm{USFO}}\).
4. On each selected equilibrium branch over a connected region under consideration, \(K_t\) is continuous and symmetric; the declared active-set functions and limit-state functions are continuous.
5. Every event whose invariance is claimed is represented in the declared event library. No unmodelled branch, regime, constraint, or failure mode is silently treated as covered.

Then:

**(a) Realization-fiber constancy.** On each connected component \(U\) of \(C\setminus\Delta_{\mathrm{top}}\), the restricted realization map is semialgebraically trivial. Hence all fibers \(X_c\), \(c\in U\), are semialgebraically homeomorphic. In particular, their semialgebraic homeomorphism type and topological invariants determined by that type are constant on \(U\).

**(b) Local equilibrium continuation.** At every equilibrium point over \(U\) that is outside \(\Delta_{\mathrm{eq}}\), the corresponding equilibrium is locally a unique \(C^1\) graph over context, by the implicit function theorem (or its model-specific constrained analogue). This is a local branch statement, not a guarantee of one global single-valued branch over all of \(U\).

**(c) Stability-sign constancy.** Along any continuous selected branch on a connected region avoiding \(\Delta_{\mathrm{stab}}\), the number of positive and negative eigenvalues of \(K_t\) is constant. In particular, positive definiteness, if present at one point, persists throughout that branch segment as long as no eigenvalue reaches zero.

**(d) Regime and declared failure constancy.** On a connected branch region avoiding \(\Delta_{\mathrm{active}}\cup\Delta_{\mathrm{fail}}\), every declared continuous active-set function and limit-state function retains its sign. Therefore the corresponding declared active/inactive labels and pass/fail signs are constant there.

**(e) Separation of event types.** No implication is asserted between \(\Delta_{\mathrm{top}}\), \(\Delta_{\mathrm{eq}}\), and \(\Delta_{\mathrm{mech}}\). They may intersect, be disjoint, or contain components of different dimensions. In particular, realization-fiber topology can remain constant while mechanical stability changes, and a topological transition need not be a failure event.

## 5. Proof

For (a), each point of \(C\setminus\Delta_{\mathrm{top}}\) lies in one of the retained connected full-dimensional cells of the chosen refinement. Distinct such cells are separated in the complement because their common lower-dimensional partition boundaries are included in \(\Delta_{\mathrm{top}}\). On each cell, Hardt triviality supplies a semialgebraic trivialization of \(\pi\); connectedness therefore gives the asserted common fiber type on each connected component of the complement.

For (b), at a point outside the projected singular set, the relevant state derivative is invertible. The implicit function theorem gives a neighborhood and a unique local \(C^1\) solution graph through that point. The theorem gives no global single-valuedness: continuation around loops may have monodromy, and branches may leave the declared state domain.

For (c), the ordered eigenvalues of a continuous real-symmetric matrix-valued map are continuous. If no eigenvalue is zero on a connected branch region, none can change sign there. The inertia is therefore constant.

For (d), each declared scalar function is continuous and nonzero on the connected branch region. A continuous nonzero real-valued function has constant sign on a connected set.

For (e), the three parts are defined by different maps and different predicates. The hypotheses impose no equality or inclusion among their zero/critical sets. The distinctions are therefore retained rather than conflated. \(\square\)

## 6. Important qualifications

1. A Hardt partition exists for semialgebraic maps, but finding an explicit partition may be computationally expensive. The theorem assumes the partition is supplied and validated.
2. The set \(\Delta_{\mathrm{top}}\) is partition-dependent and can overestimate where actual fiber topology changes. A boundary of a chosen trivializing partition is not automatically a genuine topology-change locus.
3. The projection of a singular equilibrium set can be more complicated than a smooth hypersurface; it may have multiple components, self-intersections, or positive codimension greater than one.
4. A zero eigenvalue is a candidate loss-of-invertibility event for the chosen tangent operator. If the claim is only loss of positive definiteness, the equivalent boundary condition is lambda_min(K_t)=0; for full inertia constancy, all eigenvalue crossings must be excluded, which is captured by det(K_t)=0 for a fixed-dimensional symmetric operator. Its physical interpretation depends on constraints, symmetry modes, boundary conditions, and the chosen stability definition.
5. Active-set and failure invariance applies only to the explicitly declared continuous functions on the selected branch.
6. Local IFT continuation does not imply global continuation, absence of branch switching, or uniqueness of all equilibria.
7. For non-semialgebraic constitutive laws or continuum/PDE models, the Hardt component is unavailable without a different finite-dimensional reduction or a separately justified infinite-dimensional theorem.

## 7. Certificate schema

A transition-set certificate must record:

- model ID/version, type tags, context domain and its connected components;
- realization constraints, stratification and projection;
- the exact Hardt/Whitney partition, cell dimensions, connectedness and trivialization evidence;
- the construction of \(\Delta_{\mathrm{top}}\), including whether it is only a conservative partition boundary;
- equilibrium equations, branch IDs, state domains and regularity/KKT tests;
- tangent operator, symmetry, constrained subspace, eigenvalue convention and spectral evidence;
- active-set and limit-state function libraries with sign conventions;
- intersections among transition-set components and codimension evidence;
- unmodelled branches, regimes, loads, states and failure modes;
- proof/verification method and numerical tolerances, where applicable.

Statuses are componentwise: unassessed, partition-certified, equilibrium-regular, stability-sign-certified, regime-sign-certified, transition-witnessed, indeterminate. A single Boolean stable or no-transition is insufficient.

## 8. Falsifiable benchmark sequence

1. **Planar triangle degeneracy:** compare the nondegenerate and degenerate realization fibers; calculate rigidity-rank and fiber invariants. Distinguish a genuine fiber transition from a rank diagnostic alone.
2. **Fixed-length planar C4:** use the exact linkage stratification as a geometric test; do not infer mechanical stability from its configuration-space strata.
3. **Shallow arch:** continue equilibrium branches in load, locate singular \(D_zF\), and independently track tangent eigenvalues. Test whether equilibrium and stability event sets coincide.
4. **Cable/truss slackening:** track active-set functions and verify regime changes independently of realization-fiber topology.
5. **Semialgebraic toy family:** compute an explicit Hardt partition and verify fiber invariants within each retained cell and across partition boundaries.
6. **Failure-surface crossing:** prescribe a limit-state function and verify sign constancy off its zero set; do not identify the selected limit state with all possible structural failure modes.

Every benchmark must report exact model equations, context domain, partition or continuation method, solver/version, tolerances, branch identifiers, and independent checks. Finite sampling alone is not a proof of a global transition set.

## 9. Relation to Context-Transition Theorem

- CT-1/CT-2 supply the topological triviality mechanisms used in part (a).
- CT-3 supplies local branch continuation in part (b).
- CT-3S supplies the local positive-definiteness radius; STS-1(c) states the more general inertia constancy away from zero eigenvalues along a continuous branch.
- CT-4 is a local conjunction. STS-1 organizes the corresponding event sets over a declared semialgebraic context domain.
- Neither theorem establishes MP-3 response equivalence or MP-4 failure equivalence without additional response and failure correspondence.

## 10. Literature basis

- Hardt (1980), “Semi-algebraic local-triviality in semi-algebraic mappings,” *American Journal of Mathematics* 102(2), 291–302.
- Thom (1969), “Ensembles et morphismes stratifiés,” *Bulletin of the AMS* 75, 240–284.
- Mather, *Notes on Topological Stability*.
- Goresky & MacPherson (1988), *Stratified Morse Theory*.
- Lee (2013), *Introduction to Smooth Manifolds*, 2nd ed.
- Weyl eigenvalue perturbation inequality for symmetric operators.


## 11. Current exact benchmark instantiations

The following implementations exercise separate parts of STS-1:

1. **Analytic toy family** — STRUCTURAL_TRANSITION_TOY_BENCHMARK.md: exact fiber transition at \(c=0\), regular equilibrium branch, and independently declared tangent/active/failure events.
2. **Fixed-length C4 context family** — FIXED_LENGTH_C4_CONTEXT_TRANSITIONS.md: for lengths \((4,3,3,b)\), \(b\in(1,3)\), the exact fiber types are two disjoint circles for \(b<2\), a two-circle wedge at \(b=2\), and one circle for \(b>2\). Thus \(\Delta_{\rm top}=\{b=2\}\). The rigidity-rank drop also occurs at \(b=2\), but is independently derived and is not used as a substitute for the global topology calculation.
3. **Independent modal stability layer** — in the same C4 context benchmark, a declared one-mode potential has its equilibrium/stability transition at \(\lambda=1\), giving a horizontal event locus distinct from the C4 geometric locus \(b=2\). This is a separation demonstrator, not a calibrated C4 material model.
4. **Shallow two-bar arch** — SHALLOW_ARCH_FOLD_CONTINUATION.md: an axial-energy model has a unique load-controlled fold defined by \(L_*^3=80\), with rational enclosures for fold height and load and exact sign brackets for both equilibrium branches at \(P=1/10\).

The C4 and arch results are model-scoped. They do not establish general mechanical equivalence, safety, or coverage of unmodeled modes. The next stronger test is a mechanically coupled C4/frame model in which the tangent operator is derived from the same geometry, constitutive law, and load path as the realization family.
