import Mathlib

/-!
# CertifiedRadius: corrected algebraic core

This file contains only the corrected, elementary statements that can be
separated from the external continuum/PDE hypotheses. It is not a proof of
physical model validity or of the full certification pipeline.

The exponent is a natural number so that the SIMP interpolation uses ordinary
natural powers. This makes the intended monotonicity domain explicit.
-/

namespace CertifiedRadius

/-- SIMP interpolation with a natural-number penalization exponent. -/
def simpAlpha (rhoMin : ℝ) (p : ℕ) (s : ℝ) : ℝ :=
  rhoMin + (1 - rhoMin) * s ^ p

/-- Local lower floor, taking the maximum of the material floor and
the nominal floor reduced by the radius. -/
def rhoLoc (rhoMin rhoMin0 r : ℝ) : ℝ :=
  max rhoMin (rhoMin0 - r)

/-- Monotonicity holds on the nonnegative half-line, not on all of ℝ
for arbitrary even exponents. -/
theorem simpAlpha_monotone_nonneg
    {rhoMin s₁ s₂ : ℝ} {p : ℕ}
    (hMin : 0 ≤ rhoMin) (hMax : rhoMin ≤ 1)
    (hS₁ : 0 ≤ s₁) (hS : s₁ ≤ s₂) :
    simpAlpha rhoMin p s₁ ≤ simpAlpha rhoMin p s₂ := by
  unfold simpAlpha
  have hCoeff : 0 ≤ 1 - rhoMin := by linarith
  have hPow : s₁ ^ p ≤ s₂ ^ p :=
    pow_le_pow_left₀ hS₁ hS p
  exact add_le_add_left (mul_le_mul_of_nonneg_left hPow hCoeff) _

/-- Coordinate-floor soundness requires bounds on both arguments of max. -/
theorem rhoLoc_le_coord
    {rhoMin rhoMin0 deltaRhoI r : ℝ}
    (hMin : rhoMin ≤ rhoMin0 + deltaRhoI)
    (hCoord : rhoMin0 - r ≤ rhoMin0 + deltaRhoI) :
    rhoLoc rhoMin rhoMin0 r ≤ rhoMin0 + deltaRhoI := by
  unfold rhoLoc
  exact max_le hMin hCoord

/-- Genuine triangle-inequality decomposition of sharp-model transfer error.
The model discrepancy and perturbation discrepancy are separate premises. -/
theorem sharp_transfer_triangle
    {qSharpNominal qRegNominal qSharpPert epsilonModel epsilonPert : ℝ}
    (hModel : |qSharpNominal - qRegNominal| ≤ epsilonModel)
    (hPert : |qSharpPert - qSharpNominal| ≤ epsilonPert) :
    |qSharpPert - qRegNominal| ≤ epsilonPert + epsilonModel := by
  calc
    |qSharpPert - qRegNominal|
        = |(qSharpPert - qSharpNominal) +
            (qSharpNominal - qRegNominal)| := by congr 1 <;> ring
    _ ≤ |qSharpPert - qSharpNominal| +
        |qSharpNominal - qRegNominal| := abs_add _ _
    _ ≤ epsilonPert + epsilonModel := add_le_add hPert hModel

/-- A nonnegative transfer factor makes the radius budget monotone. -/
theorem radius_budget_mono
    {E factor r₁ r₂ : ℝ}
    (hFactor : 0 ≤ factor) (hRadius : r₁ ≤ r₂) :
    E + factor * r₁ ≤ E + factor * r₂ := by
  exact add_le_add_left (mul_le_mul_of_nonneg_left hRadius hFactor) E

/-- One exact bisection half-step. `keepLower = true` retains the lower
half; `false` retains the upper half. The choice of half is supplied by
the sign test, which is intentionally kept separate from this interval lemma. -/
def bisectHalf (lo hi : ℝ) (keepLower : Bool) : ℝ × ℝ :=
  let mid := (lo + hi) / 2
  if keepLower then (lo, mid) else (mid, hi)

/-- A bisection half-step preserves endpoint order. -/
theorem bisectHalf_ordered
    {lo hi : ℝ} (h : lo ≤ hi) (keepLower : Bool) :
    (bisectHalf lo hi keepLower).1 ≤
      (bisectHalf lo hi keepLower).2 := by
  cases keepLower <;> simp [bisectHalf] <;> linarith

/-- Every exact half-step halves the interval width. This is a one-step
geometric fact; it does not yet establish root bracketing or an n-step
termination theorem. -/
theorem bisectHalf_width
    (lo hi : ℝ) (keepLower : Bool) :
    (bisectHalf lo hi keepLower).2 -
      (bisectHalf lo hi keepLower).1 = (hi - lo) / 2 := by
  cases keepLower <;> simp [bisectHalf] <;> ring

end CertifiedRadius
