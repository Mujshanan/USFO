# CertifiedRadius Lean module

This directory contains two distinct artifacts:

- `Submitted.lean`: the user's source, preserved verbatim for provenance and
  theorem-level audit.
- `SubmittedRightDini.lean`: the user's consolidated right-Dini source,
  preserved verbatim for provenance and audited separately.
- `CorrectedCore.lean`: a separate corrected algebraic core with a
  nonnegative-domain SIMP monotonicity theorem, a properly bounded local
  maximum, a genuine triangle-inequality transfer decomposition, and a
  monotone radius-budget lemma.

See [the source audit](../../docs/CERTIFIED_RADIUS_SOURCE_AUDIT.md) and
[the corrected-core note](../../docs/CERTIFIED_RADIUS_CORRECTED_CORE.md), and
[the right-Dini audit](../../docs/CERTIFIED_RADIUS_RIGHT_DINI_AUDIT.md).

**Validation status:** the project pins Lean `v4.37.1` and Mathlib
`v4.37.1` and defines a dedicated GitHub Actions build for
`CorrectedCore.lean`. A repository data-validation run failed on an outdated
novelty-string assertion; the current branch test now matches the canonical
comparator wording. No successful run of the dedicated Lean workflow has
been confirmed. The corrected core is therefore **not reported as compiled
or Lean-verified**. A committed Lake manifest now locks Mathlib v4.37.1 and its transitive
packages. The manifest is based on the Mathlib v4.37.1 release manifest. Do not treat Python tests as Lean
proof validation.

Before claiming formal verification:
- pin a Lean toolchain and Mathlib revision;
- run `lake build` on both modules;
- audit all axioms and reject `sorry`;
- prove initial bracket/root existence, sign-preserving multi-step bisection
  invariants, and the n-step width bound (the core currently proves only
  endpoint ordering and width halving for one step);
- prove certified-branch soundness and positive denominator conditions;
- keep continuum/PDE and physical-model assumptions explicit.
