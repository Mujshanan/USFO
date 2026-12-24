# Corrected CertifiedRadius core

## Scope

`CorrectedCore.lean` is a second, corrected development. The original
submission remains unchanged in `Submitted.lean` for provenance. This core
does not claim that the full decision procedure, ODE/Gronwall estimate, or
physical structural model has been verified.

## Changes from the submitted source

1. The SIMP exponent is explicitly `p : ℕ`, rather than a real exponent
   accidentally coerced from a natural number in the theorem. The monotonicity
   theorem is restricted to `0 ≤ s₁ ≤ s₂`.
2. The local-floor theorem bounds both arguments of the maximum.
3. The sharp-transfer estimate is derived from two separate hypotheses:
   nominal sharp/regularised discrepancy and sharp-model perturbation error.
4. A radius-budget monotonicity lemma is stated separately and requires a
   nonnegative drift factor.
5. An exact one-step bisection interval lemma proves endpoint ordering and
   halves the interval width. It deliberately does not claim root bracketing,
   multi-step termination, or an accuracy theorem.

## What this does not prove

- Existence or uniqueness of a residual root.
- Bisection bracket invariants, termination, or width contraction.
- Positivity of the denominator in `rReg` or `rEff`.
- The continuum ODE/Gronwall estimate or the numerical values of its constants.
- Soundness of every branch of `decideCertification`.
- Physical validity, code compliance, stability, or safety of a structural
  model.

## Validation status

The source is deliberately separated from the verbatim submission. A pinned
Lean toolchain, Mathlib v4.37.1 dependency and committed Lake manifest are now
present. The first GitHub Actions attempt reached the axiom-audit stage but
failed because the library had no root module/default target. The build
configuration has since been corrected; a successful rerun is still required.
Consequently this file is **not yet reported as Lean-verified**.
