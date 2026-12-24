# CertifiedRadius Lean module

This directory contains two distinct artifacts:

- `Submitted.lean`: the user's source, preserved verbatim for provenance and
  theorem-level audit.
- `CorrectedCore.lean`: a separate corrected algebraic core with a
  nonnegative-domain SIMP monotonicity theorem, a properly bounded local
  maximum, a genuine triangle-inequality transfer decomposition, and a
  monotone radius-budget lemma.

See [the source audit](../../docs/CERTIFIED_RADIUS_SOURCE_AUDIT.md) and
[the corrected-core note](../../docs/CERTIFIED_RADIUS_CORRECTED_CORE.md).

**Validation status:** no Lean/Lake executable was available in the working
environment. Neither source file is therefore reported as compiled or
Lean-verified. Do not treat Python repository tests as Lean proof validation.

Before claiming formal verification:
- pin a Lean toolchain and Mathlib revision;
- run `lake build` on both modules;
- audit all axioms and reject `sorry`;
- add root existence, bisection invariants and width contraction;
- prove certified-branch soundness and positive denominator conditions;
- keep continuum/PDE and physical-model assumptions explicit.
