import Lake
open Lake DSL

package usfo where
  -- Keep formal verification dependencies explicit and reproducible.

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.37.1"

@[default_target]
lean_lib CertifiedRadius where
  srcDir := "formal/CertifiedRadius"
