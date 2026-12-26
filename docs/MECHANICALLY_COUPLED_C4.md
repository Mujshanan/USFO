# Mechanically Coupled C4 Linkage: Topology and a Selected Stable Branch

**Benchmark ID:** USFO-C4-TORSIONAL-SPRING-001  
**Status:** exact reduced-model benchmark; not a frame or full structural stability model.

## 1. Geometry

Use the four-bar family with lengths

\[
(\ell_{01},\ell_{12},\ell_{23},\ell_{30})=(4,3,3,b),
\qquad 1<b<3.
\]

Fix \(p_0=(0,0)\), \(p_1=(4,0)\), and parameterize the input crank by

\[
p_3=b(\cos\varphi,\sin\varphi).
\]

The point \(p_2\) is the intersection of radius-3 circles centered at \(p_1\) and \(p_3\). Their center-distance square is

\[
D^2=16+b^2-8b\cos\varphi.
\]

The intersection condition is \(D\leq6\), equivalently

\[
\cos\varphi\geq\frac{b^2-20}{8b}.
\]

The already established global fiber classification gives two circles for \(b<2\), two circles meeting at the collinear toggle for \(b=2\), and one circle for \(b>2\). Therefore

\[
\Delta_{\rm top}=\{b=2\}.
\]

## 2. Mechanical model on the same configuration family

Attach a grounded torsional spring at the input pivot, with positive stiffness \(k>0\) and zero rest angle. Its periodic potential on the crank circle is

\[
\Pi(\varphi)=k(1-\cos\varphi).
\]

This energy is defined on the same generalized coordinate that parameterizes the C4 realization family. The reduced equilibrium equation and tangent stiffness are

\[
F(\varphi)=\frac{d\Pi}{d\varphi}=k\sin\varphi,
\qquad
K_t(\varphi)=\frac{dF}{d\varphi}=k\cos\varphi.
\]

The branch \(\varphi=0\) is feasible for every \(1<b<3\), because

\[
D^2(0)=(4-b)^2<9<36.
\]

On this branch,

\[
F(0)=0,\qquad K_t(0)=k>0.
\]

The equilibrium Jacobian is nonzero, so the selected equilibrium is locally regular. The reduced tangent is strictly positive for every \(b\) in the declared open interval.

Consequently, for this **selected branch**,

\[
\boxed{\Delta_{\rm eq}^{(0)}=\varnothing,\qquad
\Delta_{\rm stab}^{(0)}=\varnothing,\qquad
\Delta_{\rm top}=\{2\}.}
\]

The superscript \((0)\) denotes the selected \(\varphi=0\) branch. This is a branch-scoped result, not a claim that no other equilibrium branch has events.

## 3. A branch that meets the geometric toggle

The same spring has another equilibrium at \(\varphi=\pi\), where

\[
F(\pi)=0,\qquad K_t(\pi)=-k<0.
\]

Its geometric feasibility margin is

\[
36-D^2(\pi)=36-(4+b)^2.
\]

Thus this branch is feasible for \(b<2\), meets the circle-tangency toggle at \(b=2\), and is infeasible for \(b>2\). The geometric transition therefore affects the admissibility of this second equilibrium, while the selected stable \(\varphi=0\) branch remains regular and strictly stable through \(b=2\).

This illustrates why event sets must be branch-scoped and why the global realization topology cannot be inferred from one equilibrium branch.

## 4. Exact rational checks

For rational \(b\in(1,3)\), the geometry at the two special crank angles is exact:

\[
D^2(0)=(4-b)^2,\qquad D^2(\pi)=(4+b)^2.
\]

The implementation uses rational arithmetic to verify:

- strict feasibility of \(\varphi=0\) throughout the declared interval;
- positive reduced tangent \(k\) on the selected branch;
- feasibility of \(\varphi=\pi\) for \(b<2\);
- toggle equality at \(b=2\);
- infeasibility of \(\varphi=\pi\) for \(b>2\).

Tests use rational samples on both sides of and at the transition. The symbolic inequalities above establish the full open-interval statements.

## 5. Scope and limitations

This is a mechanically coupled **rigid-link mechanism with one grounded torsional spring**. The energy, equilibrium equation, and tangent stiffness are derived from the same generalized coordinate and admissible C4 geometry.

It does not model axial bar deformation, bending stiffness, joint compliance at all four pivots, out-of-plane modes, buckling, imperfections, dynamics, material failure, or code checks. The reduced positive tangent certifies only local stability in the declared one-degree-of-freedom mechanism model.

It is stronger than an independent modal illustration because the equilibrium coordinate is the actual C4 input-crank coordinate and its feasibility is constrained by the C4 geometry. It is not yet the richer C4/frame model needed for engineering-scale claims.

## 6. Conclusion

This benchmark gives an exact example in which the global realization fiber changes topology at \(b=2\), while a selected, mechanically coupled equilibrium branch remains regular and strictly stable across that parameter. A different equilibrium branch terminates at the toggle.

The result supports the central non-conflation principle of the consolidated framework, but is a model-specific demonstration rather than a new general theorem.
