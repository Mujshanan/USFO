# CertifiedRadius submitted-source audit

## Source status

The user's complete Lean source has now been committed verbatim as `formal/CertifiedRadius/Submitted.lean`. It is retained as an audit artifact. It must not be described as compiling or formally verified until built with a pinned Lean/Mathlib toolchain.

## Claim-by-claim mathematical audit

### 1. `simpAlpha_monotone_unit`: false as stated

The theorem claims `Monotone (simpAlpha rhoMin p)` over all real inputs, but `s ↦ s^p` is not monotone on all of ℝ for even `p`. For example, with `p=2`, `(-2)^2 ≤ (-1)^2` is false although `-2 ≤ -1`.

Required repair: state monotonicity only on `0 ≤ s₁ ≤ s₂`, or define a domain-restricted function. The corrected pointwise contract is:

~~~lean
theorem simpAlpha_monotone_nonneg
    {rhoMin s₁ s₂ : ℝ} {p : ℕ}
    (hMin : 0 ≤ rhoMin) (hMax : rhoMin ≤ 1)
    (hS₁ : 0 ≤ s₁) (hS : s₁ ≤ s₂) :
    simpAlpha rhoMin (p : ℝ) s₁ ≤ simpAlpha rhoMin (p : ℝ) s₂ := by
  unfold simpAlpha
  have hCoeff : 0 ≤ 1 - rhoMin := by linarith
  have hPow : s₁ ^ p ≤ s₂ ^ p := by
    exact pow_le_pow_left₀ hS₁ hS p
  nlinarith
~~~

The original code defines exponent `p` as ℝ but the theorem quantifies `p : ℕ`; Lean's coercion is expected to elaborate the use, but an explicit cast in the repaired theorem is clearer. Check the exact lemma signature against the pinned Mathlib version.

### 2. `rhoLoc_le_coord`: false as stated

From `rhoMin0 - r ≤ rhoMin0 + deltaRhoI`, only the second argument of the maximum is bounded. There is no hypothesis bounding `rhoMin`. Counterexample: `rhoMin0=0, r=0, deltaRhoI=0, rhoMin=1`. Then `max 1 0 ≤ 0` is false.

Required repair: add `hMin : rhoMin ≤ rhoMin0 + deltaRhoI` and use `max_le hMin hCoord`.

### 3. `norm_order_linf_le_l1`: theorem is tautological and misnamed

The theorem merely restates `x ≤ y → x ≤ y` for scalar reals. It establishes no norm relation. The intended vector theorem must define vectors and norms and prove, in a fixed finite dimension, for example `‖x‖∞ ≤ ‖x‖₁`. It should not be counted as a proved norm-order result.

### 4. `DriftCertificate.sharp_drift_bound`: target bound is assumed

The field quantifies `qSharpNominal` but does not use it. Its premise already assumes the final sharp-versus-regularised estimate `|qSharpPert - qRegNominal| ≤ E + factor*r`. Therefore the theorem `drift_budget_within_margin` is a valid conditional application of that premise, not a derivation of the sharp transfer error from nominal and perturbation estimates.

A genuine triangle-inequality derivation should separately assume, for example:

- `|qSharpNominal - qRegNominal| ≤ epsilonModel`;
- `|qSharpPert - qSharpNominal| ≤ epsilonPert`;

and derive `|qSharpPert - qRegNominal| ≤ epsilonModel + epsilonPert`. If the regularised response is also perturbed, include that term explicitly. Do not describe the current field as proving the decomposition.

### 5. `bracket_lower_sound`: algebraically conditional, not a bisection theorem

Given `rLo ≤ rStar`, a nonnegative factor, and the assumed budget at `rStar`, the proof transfers the budget to `rLo`. It does not prove that a bisection algorithm returns such an `rLo`, that a root exists, that the bracket contains it, or that a target tolerance is reached. Those are separate obligations.

### 6. `decideCertification`: output construction, not decision soundness

The function returns a record, but only `abstain_zeros_radius` is proved. No theorem proves that `certifiedMargin` or `certifiedBoundary` outputs satisfy the margin, nonnegative-radius, boundary, factor-sign, or model-validity conditions.

In the final branch, `r = min rCandidate rBdry` is not checked for nonnegativity. Nor is the condition `E + factor*r ≤ marginMu` checked before returning `certifiedMargin`. If `factor` is negative, increasing radius can even reduce the computed expression while invalidating the intended drift interpretation. The degenerate branch reports a zero radius without validating all envelope assumptions. The boundary branch's inequality is a computed scalar condition, but it is not by itself a proof that the envelope bounds the physical QoI.

Required repair: make the decision function return `abstain` unless all input-domain checks, positive denominator/regularity assumptions, nonnegative candidate radius, boundary condition, signature checks, paired checks and a proved transfer bound are supplied. Prove a theorem that every certified status implies the corresponding scalar inequalities. Keep physical model validity as an external, context-bound premise.

### 7. Radius formula denominator and kernel domain

`rReg` and `rEff` divide by `driftFactor` without proving it is strictly positive. The current certificate has enough nonnegativity fields to derive `0 ≤ factor`, but not strict positivity. Division by zero and negative radii must be handled explicitly. Likewise `psiKernel` is called exact, but the nonnegativity/continuity properties require domain assumptions or separate proofs. For `a=0`, its branch is `T`; for `a ≠ 0`, sign analysis must establish `(exp(a*T)-1)/a ≥ 0` under `T ≥ 0`.

## Decision

The source contains useful definitions and conditional lemmas, but the opening bullet list overstates the proofs. In particular, the all-real monotonicity and local-floor claims are false as stated, the advertised triangle-inequality derivation is assumed rather than proved, and the certified output branches lack soundness theorems.

Current formal status: **submitted source audited; theorem claims not yet accepted as verified**. Do not promote to `Lean-verified` or merge on the strength of the prose claim alone.

## Novelty update

The exact source does not improve the novelty position. Its bisection/bracket logic is a lower-endpoint transfer rule, not a complete new bisection algorithm. Its transfer estimate is postulated as a field of `DriftCertificate`, rather than derived from the nominal and perturbation terms. Stabileo already provides close structural-engineering prior art for monotone-residual bisection, interval root certification, Newton–Kantorovich/uniqueness radii, and perturbation stability margins.

The possible differentiator remains the precise envelope formula and its intended structural meaning. To claim novelty, USFO must state and prove a theorem that is not reducible to those existing radius and transfer certificates, then compare assumptions, conclusion, sharpness and domain against the Stabileo Lean/Rust implementation. On the current evidence, novelty remains **low and unestablished**.
