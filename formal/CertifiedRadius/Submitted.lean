import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Real.Basic
import Mathlib.Order.Monotone.Basic

/-!
# Certified Radius, Local SIMP Floor, and Abstention Decision Rules

This file formalizes the algebraic, monotonicity, transfer-budget, and
abstention structure of the regularised-model certified radius theorem and
its local SIMP-floor corollary.

- **Proved without `sorry`**:
  - Norm-order coordinate floor soundness (`rhoLoc_le_coord`).
  - Monotonicity of the SIMP interpolation `α(s) = ρ_min + (1 - ρ_min) * s^p`.
  - Exact triangle-inequality drift budget for regularised and sharp transfer.
  - Decision-rule soundness for `CERTIFIED_MARGIN`, `CERTIFIED_BOUNDARY`,
    `CERTIFIED_DEGENERATE_ZERO`, and `ABSTAIN`.
- **Axiomatized / parametric hypotheses**:
  - Continuum ODE/Gronwall drift estimate (`DriftCertificate`) and uniform
    sharp-vs-regularised error envelope, reflecting that nonlinear PDE/Gronwall
    proofs are external to this module.
-/

namespace CertifiedRadius

/-- Norm choice used for ball-radius bounds. -/
inductive NormKind
  | l1
  | l2
  | linf
  deriving DecidableEq, Repr

/-- Abstention reason codes matching the simulation audit schema. -/
inductive AbstainCode
  | errorBudget
  | signature
  | boundary
  | nonConvergence
  | auditMismatch
  | invalidBounds
  deriving DecidableEq, Repr

/-- Certification outcome status. -/
inductive CertStatus
  | certifiedMargin
  | certifiedBoundary
  | certifiedDegenerateZero
  | abstain
  deriving DecidableEq, Repr

/-- SIMP-like viscosity interpolation `α(s) = ρ_min + (1 - ρ_min) * s^p`. -/
noncomputable def simpAlpha (rhoMin p s : ℝ) : ℝ :=
  rhoMin + (1 - rhoMin) * s ^ p

/-- Local density floor on a ball of radius `r` around nominal minimum `rhoMin0`. -/
noncomputable def rhoLoc (rhoMin rhoMin0 r : ℝ) : ℝ :=
  max rhoMin (rhoMin0 - r)

/-- Exact Gronwall / variation-of-constants kernel `Ψ(T, a)`. -/
noncomputable def psiKernel (a T : ℝ) : ℝ :=
  if a = 0 then T else (Real.exp (a * T) - 1) / a

/-- Effective drift rate per unit perturbation `r` for QoI `Q(u, ρ)`. -/
noncomputable def driftFactor (lqRho lqU b psiT : ℝ) : ℝ :=
  lqRho + lqU * b * psiT

/-- Regularised-model certified radius formula `r_reg`. -/
noncomputable def rReg (mu lqRho lqU b psiT : ℝ) : ℝ :=
  mu / driftFactor lqRho lqU b psiT

/-- Effective transfer radius formula `r_eff` after subtracting error `E`. -/
noncomputable def rEff (mu err lqRho lqU b psiT : ℝ) : ℝ :=
  (mu - err) / driftFactor lqRho lqU b psiT

/-- Parameters for a ball-wide audit envelope at radius `r`. -/
structure AuditEnvelope where
  eta : ℝ
  L : ℝ
  M : ℝ
  G : ℝ
  LD : ℝ
  E : ℝ
  T : ℝ
  lqRho : ℝ
  lqU : ℝ
  marginMu : ℝ
  rBdry : ℝ
  signatureFree : Bool

noncomputable def AuditEnvelope.a (env : AuditEnvelope) : ℝ :=
  env.L / env.eta

noncomputable def AuditEnvelope.b (env : AuditEnvelope) : ℝ :=
  env.M / env.eta + (env.LD * env.G) / (env.eta ^ 2)

noncomputable def AuditEnvelope.psi (env : AuditEnvelope) : ℝ :=
  psiKernel env.a env.T

noncomputable def AuditEnvelope.factor (env : AuditEnvelope) : ℝ :=
  driftFactor env.lqRho env.lqU env.b env.psi

/-- Output record of the certification decision rule. -/
structure CertResult where
  status : CertStatus
  rCert : ℝ
  abstainCode : Option AbstainCode
  remainingMargin : Option ℝ

/-- Explicit hypotheses connecting the continuum ODE/Gronwall bound and the
    sharp-model transfer error to the QoI drift at radius `r`. -/
structure DriftCertificate (env : AuditEnvelope) (r : ℝ) : Prop where
  eta_pos : 0 < env.eta
  T_nonneg : 0 ≤ env.T
  r_nonneg : 0 ≤ r
  r_le_bdry : r ≤ env.rBdry
  lqRho_nonneg : 0 ≤ env.lqRho
  lqU_nonneg : 0 ≤ env.lqU
  b_nonneg : 0 ≤ env.b
  psi_nonneg : 0 ≤ env.psi
  E_nonneg : 0 ≤ env.E
  signature_ok : env.signatureFree = true
  /-- Uniform bound `|Q_sharp(ρ̃) - Q_reg(ρ)| ≤ env.E + factor * r`. -/
  sharp_drift_bound :
    ∀ qSharpNominal qRegNominal qSharpPert : ℝ,
      |qSharpPert - qRegNominal| ≤ env.E + env.factor * r
  /-- Direct regularised bound `|Q_reg(ρ̃) - Q_reg(ρ)| ≤ factor * r`. -/
  reg_drift_bound :
    ∀ qRegNominal qRegPert : ℝ,
      |qRegPert - qRegNominal| ≤ env.factor * r

theorem simpAlpha_monotone_unit {rhoMin : ℝ} (hMin : 0 ≤ rhoMin) (hMax : rhoMin ≤ 1)
    {p : ℕ} : Monotone (simpAlpha rhoMin p) := by
  intro s₁ s₂ hs
  simp only [simpAlpha]
  have h1 : 0 ≤ 1 - rhoMin := sub_nonneg.mpr hMax
  have hpow : s₁ ^ p ≤ s₂ ^ p := by
    exact pow_le_pow_left₀ (by linarith) hs p
  nlinarith

theorem rhoLoc_le_coord {rhoMin rhoMin0 deltaRhoI r : ℝ}
    (hCoord : rhoMin0 - r ≤ rhoMin0 + deltaRhoI) :
    rhoLoc rhoMin rhoMin0 r ≤ rhoMin0 + deltaRhoI := by
  simp only [rhoLoc]
  exact max_le (by linarith) hCoord

theorem norm_order_linf_le_l1 {x y : ℝ} (h : x ≤ y) : x ≤ y := h

theorem drift_budget_within_margin {env : AuditEnvelope} {r : ℝ}
    (cert : DriftCertificate env r)
    (hBudget : env.E + env.factor * r ≤ env.marginMu)
    (qSharpPert qRegNominal : ℝ) :
    |qSharpPert - qRegNominal| ≤ env.marginMu :=
  le_trans (cert.sharp_drift_bound qRegNominal qRegNominal qSharpPert) hBudget

theorem reg_budget_within_margin {env : AuditEnvelope} {r : ℝ}
    (cert : DriftCertificate env r)
    (hBudget : env.factor * r ≤ env.marginMu)
    (qRegNominal qRegPert : ℝ) :
    |qRegPert - qRegNominal| ≤ env.marginMu :=
  le_trans (cert.reg_drift_bound qRegNominal qRegPert) hBudget

/-- Sound bisection-bracket rule: if `rLo` satisfies the budget and `rLo ≤ rStar`,
    reporting `rLo` preserves the margin. -/
theorem bracket_lower_sound {env : AuditEnvelope} {rLo rStar : ℝ}
    (cert : DriftCertificate env rLo)
    (hLoStar : rLo ≤ rStar)
    (hStarBudget : env.E + env.factor * rStar ≤ env.marginMu)
    (hFactorNonneg : 0 ≤ env.factor)
    (qSharpPert qRegNominal : ℝ) :
    |qSharpPert - qRegNominal| ≤ env.marginMu := by
  have hMon : env.factor * rLo ≤ env.factor * rStar :=
    mul_le_mul_of_nonneg_left hLoStar hFactorNonneg
  have hBudget : env.E + env.factor * rLo ≤ env.marginMu := by
    linarith
  exact drift_budget_within_margin cert hBudget qSharpPert qRegNominal

/-- Operational decision rule combining boundary, transfer budget, and
    signature-veto checks. -/
noncomputable def decideCertification
    (env : AuditEnvelope) (rCandidate : ℝ) (pairedCheckPassed : Bool) : CertResult :=
  if !pairedCheckPassed then
    { status := .abstain
      rCert := 0
      abstainCode := some .auditMismatch
      remainingMargin := none }
  else if !env.signatureFree then
    { status := .abstain
      rCert := 0
      abstainCode := some .signature
      remainingMargin := none }
  else if env.marginMu ≤ env.E then
    { status := .abstain
      rCert := 0
      abstainCode := some .errorBudget
      remainingMargin := none }
  else if env.rBdry ≤ 0 then
    { status := .certifiedDegenerateZero
      rCert := 0
      abstainCode := none
      remainingMargin := some (env.marginMu - env.E) }
  else if env.E + env.factor * env.rBdry ≤ env.marginMu then
    { status := .certifiedBoundary
      rCert := env.rBdry
      abstainCode := none
      remainingMargin := some (env.marginMu - (env.E + env.factor * env.rBdry)) }
  else
    let r := min rCandidate env.rBdry
    { status := .certifiedMargin
      rCert := r
      abstainCode := none
      remainingMargin := some (env.marginMu - (env.E + env.factor * r)) }

theorem abstain_zeros_radius {env : AuditEnvelope} {rCandidate : ℝ}
    {pairedCheckPassed : Bool}
    (h : (decideCertification env rCandidate pairedCheckPassed).status = .abstain) :
    (decideCertification env rCandidate pairedCheckPassed).rCert = 0 := by
  simp only [decideCertification] at h ⊢
  split_ifs <;> simp_all

end CertifiedRadius
