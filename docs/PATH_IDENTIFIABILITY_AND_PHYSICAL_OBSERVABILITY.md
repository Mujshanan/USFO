# Transformation-Aware Path Identifiability and Physical Observability

**Research ID:** USFO-PATH-IDENTIFIABILITY-002  
**Version:** 0.1.0  
**Date:** 2026-12-25  
**Status:** Mathematical specification and conditional results; no implementation, structural experiment, or formal proof-assistant verification claimed.

## 1. Scope

This document extends the mechanically derived, set-valued load-transfer corridor framework. It addresses whether path-ensemble identifiability is preserved under structural transformations, and whether additional measurements can physically resolve decomposition ambiguity.

Distinguish:
1. equilibrium state and stress field;
2. transfer observables across declared physical interfaces;
3. admissible path ensembles representing those transfers;
4. equivalence classes of ensembles indistinguishable under the declared observations;
5. a selected representative, which is not necessarily a uniquely existing physical path system.

## 2. Observational equivalence

Let the admissible source and target ensemble spaces be \(\mathcal Q_A,\mathcal Q_B\), with transfer operators
\[
\mathcal A_A:\mathcal Q_A\to\mathcal T_A,\qquad
\mathcal A_B:\mathcal Q_B\to\mathcal T_B.
\]
Define
\[
Q_1\sim_A Q_2\iff\mathcal A_A(Q_1)=\mathcal A_A(Q_2),
\]
and analogously for the target. The data identify an equivalence class \(\mathcal Q_A/\!\sim_A\), not necessarily one decomposition.

For finite path weights \(x\in\mathfrak D\subseteq\mathbb R^N\) and transfer matrix \(M\), uniqueness is equivalent to
\[
(\mathfrak D-\mathfrak D)\cap\ker M=\{0\}.
\]
If this intersection contains a nonzero vector, distinct admissible ensembles produce identical transfer data.

## 3. Transformation compatibility

Let \(H_Q:\mathcal Q_A\to\mathcal Q_B\) map ensembles and \(H_T:\mathcal T_A\to\mathcal T_B\) map transfer objects. The exact commuting condition is
\[
\boxed{\mathcal A_B\circ H_Q=H_T\circ\mathcal A_A.}
\tag{1}
\]

### Theorem CXXVI — Preservation of path-equivalence classes

Assume:
- \(H_Q\) is bijective between the declared admissible ensemble spaces;
- \(H_T\) is injective on the source transfer image;
- (1) holds exactly.

Then
\[
Q_1\sim_AQ_2\iff H_Q(Q_1)\sim_BH_Q(Q_2),
\]
and \(H_Q\) induces a bijection between the quotient spaces of observational equivalence classes.

**Proof.** The commuting identity transports equality of source transfers to equality of target transfers. Injectivity of \(H_T\) gives the converse. Bijectivity of \(H_Q\) gives surjectivity on target equivalence classes.

Thus exact bijective transformation preserves singleton versus non-singleton observational fibers.

### Theorem CXXVII — Quantitative identifiability transfer

Suppose
\[
\|\mathcal A_A(Q_1)-\mathcal A_A(Q_2)\|\ge c_A\|Q_1-Q_2\|,
\]
\[
\|H_T(t_1)-H_T(t_2)\|\ge c_T\|t_1-t_2\|,
\qquad
\|H_Q(Q_1)-H_Q(Q_2)\|\le L_Q\|Q_1-Q_2\|,
\]
with positive \(c_A,c_T\) and finite \(L_Q\). Under (1),
\[
\boxed{c_B\ge\frac{c_Tc_A}{L_Q}>0.}
\]
A transformation can preserve exact uniqueness while degrading conditioning if transfer differences are strongly contracted or ensemble distances strongly amplified.

### Theorem CXXVIII — Approximate commuting relation

If instead
\[
\|\mathcal A_B(H_QQ)-H_T(\mathcal A_AQ)\|\le\varepsilon_T,
\]
then
\[
\begin{aligned}
&\|\mathcal A_B(H_QQ_1)-\mathcal A_B(H_QQ_2)\|\\
&\quad\ge\frac{c_Tc_A}{L_Q}\|H_QQ_1-H_QQ_2\|-2\varepsilon_T.
\end{aligned}
\]
This is a resolution-dependent separation bound, not a global exact-injectivity theorem. A positive right-hand side certifies distinction for that pair; a nonpositive bound does not prove non-uniqueness.

## 4. Topology-changing transformations

For topology changes, replace \(H_Q\) by a relation
\[
\mathcal K_Q\subseteq\mathcal Q_A\times\mathcal Q_B.
\]
Complete coverage requires
\[
\operatorname{dom}\mathcal K_Q=\mathcal Q_A,\qquad
\operatorname{ran}\mathcal K_Q=\mathcal Q_B.
\]
Coverage alone does not preserve identifiability. A quotient-level correspondence additionally needs equivalence compatibility and class-level forward/backward coverage. If one source equivalence class maps to multiple target classes, or multiple source classes collapse into one, identifiability has changed.

### Theorem CXXIX — Transformation-induced identifiability loss

If source-distinguishable ensembles correspond to target ensembles with identical target transfer, the transformation loses identifiability. If source-equivalent ensembles correspond to target ensembles with different target transfer, it fails to preserve observational equivalence. This follows directly from the definitions and must be checked on the declared correspondence relation.

A simple information-loss example is \(\mathcal Q_A=\mathbb R^2\), \(\mathcal A_A(x,y)=(x,y)\), and target map \(H_Q(x,y)=x\), \(\mathcal A_B(z)=z\). Source ensembles with equal \(x\) but different \(y\) collapse to one target ensemble. Forward coverage does not imply injectivity.

## 5. Minimal additional linear measurements

Let \(\mathfrak D\subseteq\mathbb R^N\), existing observations \(y=Mx\), and
\[
V=\operatorname{span}(\mathfrak D-\mathfrak D),\qquad
W=V\cap\ker M.
\]
For additional observations \(Cx\), exact identification is equivalent to
\[
\boxed{\ker(C)\cap W=\{0\}.}
\]

### Theorem CXXX — Minimum number of unrestricted scalar measurements

If arbitrary independent scalar linear measurements are available, the minimum number required is
\[
m_{\min}=\dim W.
\]
For a restricted candidate library, a sufficient set exists iff its restricted rows span \(W^*\). Minimum-cost selection is a minimum-weight linear-matroid basis only under additive costs and absent extra placement/group constraints.

## 6. Physical-observability obstruction

### Theorem CXXXI

Suppose every physically admissible measurement factors through the existing transfer operator:
\[
m=G_m\circ\mathcal A.
\]
Then no such measurement can distinguish two members of the same transfer-equivalence class.

For the merge-split family
\[
x(\lambda)=(\lambda,1-\lambda,1-\lambda,\lambda),\quad 0\le\lambda\le1,
\]
all edge transfers and cut resultants agree. Measuring every cut therefore cannot identify the path pairing. An algebraic observable such as \(x_1\) would distinguish decompositions, but is not automatically a physically realizable measurement.

## 7. Nonlinear and noisy observability

### Theorem CXXXII

For nonlinear observations \(\mathcal O_C\), global identification requires injectivity on the admissible set. A full-rank Jacobian can establish local identifiability under suitable regularity, not global injectivity.

A global stability margin is
\[
c_{\rm obs}=\inf_{Q_1\ne Q_2}
\frac{\|\mathcal O_C(Q_1)-\mathcal O_C(Q_2)\|}{\|Q_1-Q_2\|}.
\]
If \(c_{\rm obs}>0\), inverse reconstruction is Lipschitz with constant at most \(1/c_{\rm obs}\). If it is zero, uniqueness may still hold, but stable reconstruction is not certified.

## 8. Physical observability hierarchy

The proposed hierarchy is
\[
\text{equilibrium state}
\to\text{stress field}
\to\text{interface transfer}
\to\text{path ensemble}
\to\text{selected representation}.
\]
Each map may discard information. The injectivity, fibers, and stability of each transition must be assessed separately.

Three defensible responses to non-identifiability are:
1. enrich the physical model with independently justified observables;
2. define paths through an operationally measurable transfer criterion;
3. retain the equivalence class instead of forcing a unique path.

Regularization or optimization may select a representative, but selection does not prove physical uniqueness.

## 9. Fail-closed certificate

Proposed certificate:
\[
\mathfrak C_{\rm ID}=(
\mathcal Q_A,\mathcal Q_B,\mathcal A_A,\mathcal A_B,
\mathcal K_Q,\mathcal K_T,\varepsilon_T,c_A,c_B,
\mathcal V_{\rm coverage},\mathcal V_{\rm equivalence}).
\]
It should also record candidate measurement definitions, physical interface/sensor locations, units/orientations, calibration and uncertainty, algebraic rank evidence, and the justification that each added observable is independent of the existing transfer representation.

Proposed outcomes:
- **UNIQUE_PHYSICALLY_CERTIFIED:** algebraic uniqueness, physical measurement validity, and positive stability margin established.
- **ALGEBRAIC_ONLY:** mathematical sufficiency established but physical realizability unproven.
- **EQUIVALENCE_CLASS_CERTIFIED:** non-uniqueness characterized.
- **IDENTIFIABILITY_UNSTABLE:** uniqueness may hold but stability is inadequate.
- **TRANSFORMATION_LOSS:** correspondence demonstrably changes identifiability.
- **ABSTAIN:** insufficient evidence or incomplete coverage.

These are specification proposals, not implemented software behavior.

## 10. Literature and novelty boundary

Flow decomposition, observability, sensor placement, inverse-problem identifiability and stability are established areas. The rank/minimum-measurement results above are standard finite-dimensional linear algebra and matroid reasoning, not claimed as new.

Potential USFO contribution—still unverified—is their integration with mechanically typed structural transformations, complete equilibrium/ensemble correspondence, physically grounded transfer observables, topology-changing set-valued mappings, and fail-closed evidence requirements.

No first-of-kind claim is made. A systematic comparison with structural sensor-placement, inverse-problem, network-flow, and load-path literature remains necessary.

## 11. Validation obligations

1. Construct exact finite examples with known ambiguity spaces and verify minimum measurement counts.
2. Test restricted candidate libraries where physical measurement rows fail to span the ambiguity dual.
3. Reproduce the merge-split ambiguity and show that all cut measurements fail to resolve it.
4. Test an independently justified path-sensitive observable and state precisely what physical mechanism makes it measurable.
5. Test exact and approximate commuting transformations, including deliberate information loss.
6. Evaluate singular values and noise amplification under transformation.
7. Extend to nonlinear ensemble spaces and verify that local Jacobian rank is not mistaken for global injectivity.
8. Keep algebraic certificates separate from sensor/measurement validity and structural safety verification.

No implementation, experimental validation, independent solver validation, or proof-assistant verification is claimed.
