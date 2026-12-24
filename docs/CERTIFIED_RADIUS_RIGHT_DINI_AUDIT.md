# Right-Dini CertifiedRadius submission audit

## Provenance and status

The user's consolidated right-Dini module is preserved verbatim at
`formal/CertifiedRadius/SubmittedRightDini.lean`. It is a submitted source
artifact, not part of the corrected build root. The existing
`Submitted.lean` remains unchanged as a separate earlier artifact.

The intended Mathlib dependency is pinned by the repository's Lean 4.37.1
toolchain and Mathlib v4.37.1 Lake manifest. The first CI attempt after adding
the build root failed because the root imported `CorrectedCore` as an
unqualified top-level module even though the file is namespaced under the
`CertifiedRadius` library. The library layout has now been changed to use
`formal` as its source directory and a `formal/CertifiedRadius.lean` root
that imports `CertifiedRadius.CorrectedCore`. A fresh Lean run is required to
validate this repair.

## Mathematical and proof-contract findings

### 1. Right-Dini comparison: valid intended route, unverified wrapper

Pinned Mathlib v4.37.1 defines
`le_gronwallBound_of_liminf_deriv_right_le` with the following essential
contract: continuity on `Icc a b`, a right-liminf slope condition on
`Ico a b`, an initial upper bound, and a pointwise differential inequality
`f' x ≤ K * f x + ε`. It concludes a bound by
`gronwallBound δ K ε (x-a)`.

This is a suitable theorem for the intended right-Dini comparison. A
`HasDerivWithinAt` hypothesis can in principle supply the required strict
eventual-slope condition. However, the submitted invocation relies on the
exact method name and argument order
`liminf_right_slope_le`, and its endpoint membership proof and algebraic
rewriting have not yet been compiled against the pinned revision. The wrapper
must therefore remain classified as **unverified**, not proved.

The target expression is algebraically consistent with Mathlib's bound:
for `a ≠ 0`,
`gronwallBound e0 a b T = exp (a*T) * e0 + b * psi a T`;
for `a = 0`, both sides reduce to `e0 + b*T`.

### 2. SIMP monotonicity remains false as stated

The theorem claims monotonicity over all real `s`, but for even `p`,
`s ↦ s^p` is not monotone on all of `ℝ`. For example, with `p=2`,
`-2 ≤ -1` while `(-2)^2 ≤ (-1)^2` is false. There is also a type-level
mismatch: the definition declares the exponent parameter `p : ℝ`, while
the theorem binds `p : ℕ`. The theorem therefore coerces the natural
exponent into a real exponent; its proof's `s ^ p` term is a natural power.
The submitted `pow_le_pow_left₀` step does not by itself bridge these
different exponent operations. Finally, it tries to derive `0 ≤ s₁` by
`linarith` without such a hypothesis.

Repair: declare the exponent as `p : ℕ` in the definition itself, require
`0 ≤ s₁` (and hence `0 ≤ s₂`), and retain `0 ≤ rhoMin ≤ 1`. Prove
monotonicity only on the nonnegative density domain.

### 3. Local density-floor bound remains under-specified

From
`rhoMin0 - r ≤ rhoMin0 + deltaRhoI` alone one cannot conclude
`max rhoMin (rhoMin0-r) ≤ rhoMin0+deltaRhoI`. A separate hypothesis
`rhoMin ≤ rhoMin0 + deltaRhoI` is required.

### 4. Drift hypotheses still assume the target conclusion

`DriftCertificate.sharp_drift_bound` quantifies
`qSharpNominal` but does not use it. It directly assumes the final
sharp-versus-regularized perturbation estimate. Thus
`drift_budget_within_margin` is a conditional consequence of an assumed
target envelope, not a derivation from the right-Dini comparison theorem.

A genuine transfer proof needs separate premises, for example:
- nominal model discrepancy
  `|qSharpNominal - qRegNominal| ≤ E`;
- sharp-model perturbation
  `|qSharpPert - qSharpNominal| ≤ factor*r`;

then combine them by the triangle inequality. If the right-Dini result is
intended to establish the second premise, connect its state-error bound to
the QoI Lipschitz estimate explicitly.

### 5. The bisection lemma is only conditional order transfer

`bracket_lower_sound` assumes an upper endpoint budget and nonnegative
factor, then transfers the budget to a lower radius. It does not establish
that the endpoints bracket a root, that a root exists or is unique, that an
iteration terminates, or that a returned interval has a target width.

### 6. Decision-rule soundness remains incomplete

`abstain_zeros_radius` proves only that an abstention result has zero radius.
The function can return `certifiedMargin` with a negative
`rCandidate`, because no nonnegativity check is made. It also has no
certified-branch theorem proving the reported radius is nonnegative, lies
within the boundary, and satisfies the transfer budget. The decision rule
does not consume a `DriftCertificate` or verify the assumptions needed by
the envelope.

The positive-boundary branch is guarded by its budget inequality, but that
alone does not establish the broader certificate contract. The degenerate
zero branch is a policy outcome and should be distinguished from a
positive-radius mechanical certificate.

### 7. Denominator and kernel obligations remain

`rReg` and `rEff` divide by `driftFactor` without requiring it to be
strictly positive. `psi` is defined at zero and avoids division there, but
its nonnegativity and continuity properties are not proved in this module.

## Recommended next proof sequence

1. Compile a minimal right-Dini lemma against Mathlib v4.37.1, separately
   proving the `HasDerivWithinAt` to strict liminf-slope bridge.
2. Prove `0 ≤ psi a T` for `T ≥ 0` for all real `a`, and establish the
   `gronwallBound` identity by cases on `a=0`.
3. Restrict SIMP monotonicity to nonnegative densities.
4. Add the missing local-floor hypothesis.
5. Replace the assumed sharp transfer bound with nominal discrepancy plus
   perturbation premises and a triangle-inequality theorem.
6. Redesign `decideCertification` to abstain on invalid/negative radii,
   nonpositive denominators, missing envelope premises, or failed paired
   checks; prove each certified status implies its exact scalar certificate.
7. Only then add a multi-step bisection algorithm with bracket invariants,
   termination/width proofs, and root existence/uniqueness assumptions.

No physical safety, code compliance, or structural adequacy follows from these
algebraic statements alone.
