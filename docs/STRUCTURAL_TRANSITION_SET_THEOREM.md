# Structural transition analysis (STS-1)

**Status:** supporting transition-analysis component of [Context-Dependent Structural Realization and Verification](STRUCTURAL_REALIZATION_VERIFICATION.md), not a separate universal theory.

## 1. Scope

For a declared finite-dimensional model, let

\[
\mathcal R=\{(x,c):g(x,c)=0,\ h(x,c)\geq0\},
\qquad \pi:\mathcal R\to C.
\]

Mechanical equilibrium is \(F(x,c)=0\), with a declared constrained tangent operator \(K_t\) derived from the same model.

STS-1 organizes three distinct questions:

- realization-fiber local triviality;
- regularity and continuation of selected equilibrium branches;
- stability classification along selected branches.

Active-set and limit-state events are included only when their functions and domains are explicitly declared.

## 2. Correct transition-set semantics

### Topology

\(\Delta_{\rm top}\) is the locus where the realization projection fails to be locally trivial in the declared category. For semialgebraic models, Hardt's theorem gives a finite trivializing partition.

The boundary of an arbitrarily chosen Hardt partition is a **conservative certificate boundary**, not automatically the intrinsic topology-change locus. It may overestimate \(\Delta_{\rm top}\). An exact transition claim requires proving local triviality off the claimed set and nontriviality at each included point.

### Equilibrium

For an unconstrained square equilibrium system, the candidate regularity-loss set is the context projection of

\[
\{(x,c):F(x,c)=0,\ \det D_xF(x,c)=0\}.
\]

Constrained systems require the declared reduced or bordered KKT regularity test. This detects loss of the selected implicit-function regularity, not every possible global bifurcation.

### Stability

For a selected branch and a real-symmetric constrained tangent operator, the zero-eigenvalue set is a candidate event set:

\[
\Delta_{\rm stab}^{0}
=\operatorname{pr}_C\{(x,c):F(x,c)=0,\ 0\in\operatorname{spec}K_t(x,c)\}.
\]

A zero eigenvalue need not produce a sign-changing stability transition. Report the actual stability-transition locus only after determining whether the declared stability classification changes.

Thus

\[
\Delta_{\rm candidate}
=\Delta_{\rm top}\cup\Delta_{\rm eq}
\cup\Delta_{\rm stab}^{0}
\cup\Delta_{\rm active}\cup\Delta_{\rm limit}.
\]

No equality or implication among these components is assumed.

## 3. What follows away from the event sets

Under the declared hypotheses:

1. A locally trivial realization projection has constant fiber homeomorphism type on each trivializing region.
2. An equilibrium with invertible state derivative has a unique local branch by the implicit function theorem.
3. The inertia of a continuous real-symmetric tangent operator is constant along a connected branch region with no zero eigenvalue.
4. A declared continuous nonzero active-set or limit-state function retains its sign on a connected branch region.

These conclusions do not imply global branch uniqueness, complete failure coverage, dynamic stability, code compliance, or safety.

## 4. Benchmarks and claim boundary

- The family \((4,3,3,b)\), \(1<b<3\), has exact realization-fiber topology: two circles for \(b<2\), two circles meeting at a toggle for \(b=2\), and one circle for \(b>2\). Hence \(\Delta_{\rm top}=\{b=2\}\) for this family.
- The rigidity-rank projection also equals \(\{2\}\) in this family, independently derived. This does not establish a general equivalence between rank loss and topology change.
- The shallow axial arch has an exact one-degree-of-freedom axial fold with rational enclosures. It is not a complete arch/frame stability model.
- The axial-bending shallow arch has a rationally enclosed nondegenerate simple fold under nonzero load in its declared symmetric mode. Its apex bending is a lumped rotational spring, not distributed frame bending. See [SHALLOW_ARCH_BENDING_FOLD.md](SHALLOW_ARCH_BENDING_FOLD.md).
- The rigid-link C4 with grounded torsional spring has a selected \(\varphi=0\) branch with empty equilibrium-regularity and stability event sets across \(1<b<3\), while the global realization topology still changes at \(b=2\). Its \(\varphi=\pi\) equilibrium branch meets the geometric toggle at \(b=2\). See [MECHANICALLY_COUPLED_C4.md](MECHANICALLY_COUPLED_C4.md).
- The member-deformable axial-truss C4 has an explicit zero-load branch with an exact full-tangent factorization and positive-definiteness bound for every \(1<b<3\). The comparison is with the rigid reference topology transition at \(b=2\); it does not claim a global elastic bifurcation classification. See [MEMBER_DEFORMABLE_C4.md](MEMBER_DEFORMABLE_C4.md).
- The independent one-mode potential is a separation illustration only, not a C4 mechanical model.

See the normative model, transformation contract, evidence rules, and novelty boundary in [STRUCTURAL_REALIZATION_VERIFICATION.md](STRUCTURAL_REALIZATION_VERIFICATION.md).

## 5. Literature boundary

Hardt triviality, Whitney stratification, the implicit function theorem, and spectral continuity are established mathematical tools. Their application to a declared structural model is useful, but does not by itself constitute a new general theorem.
