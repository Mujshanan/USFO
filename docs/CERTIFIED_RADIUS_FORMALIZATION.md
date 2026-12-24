# Certified radius: formalization contract and evidence audit

## Status

This is a **formalization integration specification**, not a claim that the complete Lean source has been compiled in this repository. The submitted source is preserved at `formal/CertifiedRadius/Submitted.lean`; a separate corrected core is at `formal/CertifiedRadius/CorrectedCore.lean`. The project is pinned to Lean `v4.37.1` and Mathlib `v4.37.1`, and CI now requests a clean build, kernel check and axiom audit. The first Lean workflow result is pending; no theorem is labelled repository-verified yet.

The purpose is to make the proof boundary explicit, correct the two domain errors found in the submitted lemmas, and define the additional obligations needed for a defensible radius certificate.

## 1. Mathematical object

The intended pipeline is:

1. A context-dependent envelope defines a residual or margin function.
2. A bracketed root is isolated by a fuel-bounded bisection procedure.
3. The retained interval is shown to contain the designated root.
4. A radius/margin inequality is derived from independently stated nominal and perturbation bounds.
5. A typed decision layer returns a certificate or abstains with a reason.

The certificate is conditional on the correctness of the envelope and its inputs. It does not prove that the envelope represents the physical structure, that the structural model is valid, or that the design is safe or code-compliant.

## 2. Corrections required in the submitted Lean development

### 2.1 Monotonicity domain for simpAlpha

The unrestricted claim that simpAlpha is monotone on all real inputs is false for even powers. For example, with p = 2, the map s ↦ s² decreases on the negative half-line and increases on the nonnegative half-line.

The theorem must require 0 ≤ s₁ and s₁ ≤ s₂, as well as 0 ≤ rhoMin ≤ 1. The corrected statement is:

~~~lean
theorem simpAlpha_monotone_nonneg
    {rhoMin s₁ s₂ : ℝ} {p : ℕ}
    (hMin : 0 ≤ rhoMin)
    (hMax : rhoMin ≤ 1)
    (hS₁ : 0 ≤ s₁)
    (hS : s₁ ≤ s₂) :
    simpAlpha rhoMin p s₁ ≤ simpAlpha rhoMin p s₂ := by
  unfold simpAlpha
  have hCoeff : 0 ≤ 1 - rhoMin := by linarith
  have hPow : s₁ ^ p ≤ s₂ ^ p :=
    pow_le_pow_left₀ hS₁ hS p
  nlinarith
~~~

The exact tactic proof must be checked against the pinned Mathlib version.

### 2.2 Upper bound for rhoLoc

A max expression is bounded above only when both arguments are bounded above. The previous lemma omitted the bound on the first argument. The corrected contract is:

~~~lean
theorem rhoLoc_le_coord
    {rhoMin rhoMin0 deltaRhoI r : ℝ}
    (hMin : rhoMin ≤ rhoMin0 + deltaRhoI)
    (hCoord : rhoMin0 - r ≤ rhoMin0 + deltaRhoI) :
    rhoLoc rhoMin rhoMin0 r ≤ rhoMin0 + deltaRhoI := by
  unfold rhoLoc
  exact max_le hMin hCoord
~~~

### 2.3 Bisection proof obligations

The existing order, bracket-preservation and lower-endpoint/root-order results are conditional invariants. They do not establish that an initial root bracket exists.

The completed development must distinguish:

- **Initial bracket:** lo₀ ≤ hi₀, continuity on the closed interval, and endpoint signs g(lo₀) ≤ 0 ≤ g(hi₀), or the reversed-sign variant.
- **Existence:** derive a root using the intermediate value theorem; do not silently assume it in the top-level certificate theorem.
- **Invariant preservation:** each bisection step retains the root in the updated interval.
- **Width contraction:** hiₙ - loₙ ≤ (hi₀ - lo₀)/2ⁿ.
- **Accuracy:** derive an explicit endpoint or midpoint error bound from the width theorem.
- **Uniqueness:** require strict monotonicity or another root-uniqueness hypothesis if the certificate names a unique root. Sign change alone proves existence, not uniqueness.

A fuel bound is an algorithmic resource bound; it is not itself an accuracy guarantee unless combined with width contraction and an initial width/tolerance condition.

### 2.4 Drift certificate decomposition

The submitted sharp_drift_bound quantifies qSharpNominal but does not use it in the conclusion. As written, it assumes the desired sharp-versus-regular perturbed bound rather than deriving it.

The proof should expose separate premises, for example:

\[
|q_{sharp,nom}-q_{reg,nom}|\le \epsilon_{model},
\qquad
|q_{sharp,pert}-q_{sharp,nom}|\le \epsilon_{pert}.
\]

Then derive:

\[
|q_{sharp,pert}-q_{reg,nom}|
\le \epsilon_{model}+\epsilon_{pert}
\]

by the triangle inequality. If both models are perturbed, include and prove the corresponding regular-model perturbation term too. The certificate should not hide a target conclusion inside a premise.

## 3. Required theorem inventory

The machine-readable inventory is in data/certified_radius_formalization.json. The target theorem layers are:

1. Domain-bounded monotonicity and local-coordinate bounds.
2. Initial bracket well-formedness.
3. Intermediate-value root existence.
4. Bisection bracket preservation.
5. Bisection interval-width contraction.
6. Root enclosure and quantitative accuracy.
7. Nominal/perturbation error composition.
8. Explicit certificate/abstention decision rules.
9. Context binding and provenance linkage to the USFO verification record.

The implementation should separate definitions, assumptions, proved lemmas, and executable decision procedures. Avoid axioms or sorry; if any are temporarily present, make CI fail on them.

## 4. Novelty and prior-art assessment

### Established prior art

- Bisection, sign-change bracketing, the intermediate value theorem, and geometric interval contraction are classical numerical analysis.
- Lean formalizations of bisection already exist. LeanCert documents a bisection root-isolation algorithm with proved root/no-root correctness theorems, using interval evaluation and status invariants.
- Lean/Mathlib has also been used for substantial computer-assisted proofs with exact fixed-point interval arithmetic and kernel-checked certificates.
- More importantly, Stabileo is a **very close, feature-level comparator**, not merely a general formal-verification example. Its `engine/src/certify/real.rs` implements bisection for a strictly increasing residual. Its `testing/docs/CERTIFY.md` describes evaluating the residual in interval arithmetic at both ends of a bracket around the floating-point root, proving enclosure by continuity and uniqueness by monotonicity. Its Lean P-Delta library proves a Newton–Kantorovich radius, a uniqueness radius, and a perturbation-based stability margin; its certificate bundle carries radius and uniqueness-radius fields. Stabileo also has a Lean 4 structural-mechanics library, certificate verifiers, explicit uncertified outcomes, and trusted-base/maturity accounting. Its documentation separates proof of the numerical result from proof that the assembled model represents the intended physical structure.
- Triangle-inequality error composition, monotone-function order arguments, and abstention on failed preconditions are standard mathematical/software-verification patterns.

Consequently, the current theorem list does **not** support a novelty claim for a new bisection algorithm, a new root-existence theorem, or the broad architecture of Lean-certified structural results. Stabileo makes that broader claim untenable.

### Potential contribution, not yet established as novel

A possible residual distinction is the specific USFO envelope parameterization (simpAlpha, rhoLoc, psiKernel, driftFactor) and the exact target quantity it bounds. However, the main proof pattern already appears in Stabileo: monotone residual, bisection, interval-certified root bracket, uniqueness from monotonicity, plus a separately formalized nonlinear radius and stability margin. The present code summary does not establish a new theorem that exceeds those results. On the evidence currently available, the novelty potential is **low and unresolved**, not presumptively positive.

To make a distinct contribution credible, USFO would need to show a precise theorem-level delta against the Stabileo implementations: a stronger admissible domain, a sharper or more general bound, a genuinely different quantity with a new structural interpretation, or a proved connection from this radius to a structural admissibility/stability property that Stabileo does not already provide. Merely renaming a root bracket as a radius, composing the same monotonicity argument, or adding a drift budget via the triangle inequality is insufficient. A line-by-line comparison against Stabileo's Lean sources and a wider search of verified engineering assurance systems remains necessary. The present search is targeted, not systematic, and is not a patentability opinion.

### Claim boundary

Do not claim:
- a novel bisection method;
- a novel general theorem about certified radii;
- verified structural safety;
- physical validity of the envelope;
- regulator acceptance;
- novelty of the integrated architecture before broader prior-art comparison.

A defensible current claim is: **USFO is exploring a particular envelope/radius construction and checking whether its assumptions and bounds can be formalized.** Neither a novel theorem nor a distinct certification architecture is established. The next research step is a theorem-by-theorem comparison with Stabileo's monotone-root interval certificate and Newton–Kantorovich radius/stability certificate.

## 5. Validation gate

Before this module is described as formally verified:

1. Add the exact Lean source to formal/CertifiedRadius/.
2. Pin Lean and Mathlib versions in `lean-toolchain` and `lakefile.lean` (now added; dependency lock state still needs to be recorded).
3. Build from a clean checkout in CI.
4. Reject sorry, custom axioms, and unreviewed admit/unsafe escape hatches.
5. Test executable examples separately from theorem proofs.
6. Record the source commit, toolchain, dependency lock state, theorem list and build result.
7. Connect the resulting certificate to a specific structural context and provenance record; changes to the context must invalidate dependent certificates.

Until these gates pass, status remains formalization-specification, not Lean-verified.
