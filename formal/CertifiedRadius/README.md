# CertifiedRadius Lean module

This directory is reserved for the Lean 4 implementation of the certified-radius proof development.

**Current state:** the formalization contract and theorem audit are documented in [CERTIFIED_RADIUS_FORMALIZATION.md](../../docs/CERTIFIED_RADIUS_FORMALIZATION.md). The exact Lean source supplied in the discussion is not yet committed here, and no Lean toolchain is available in the repository environment used for this change. Therefore this directory does not yet contain a compiled or CI-verified Lean module.

Do not treat the theorem inventory as proof artifacts. The next source integration must:
- add the complete Lean source under this directory;
- pin Lean and Mathlib;
- repair the two domain-hypothesis issues recorded in the specification;
- add root-existence and width-contraction results;
- derive the drift budget from separate nominal and perturbation premises;
- run a clean Lake build and reject sorry/unreviewed axioms.

Until then, the status is formalization-specification, not Lean-verified.
