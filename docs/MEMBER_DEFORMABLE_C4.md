# Member-Deformable C4: Exact Equilibrium and Tangent Certificate

**Benchmark ID:** USFO-C4-AXIAL-ELASTIC-001  
**Status:** exact branch certificate for a planar axial-truss model; not a complete frame or safety model.

## 1. Model

Fix supports \(p_0=(0,0)\), \(p_1=(4,0)\), and use free coordinates \(q=(x_2,y_2,x_3,y_3)\). The three moving members \(1-2,2-3,3-0\) are linear axial springs with natural lengths \(3,3,b\), respectively, where \(1<b<3\). Their stiffness is \(k_a>0\).

A grounded torsional spring at \(p_0\) has stiffness \(k_\theta>0\), zero rest angle, and \(\varphi=\operatorname{atan2}(y_3,x_3)\). There is no external load in this benchmark.

\[
\Pi(q;b)=\frac{k_a}{2}\left[(L_{12}-3)^2+(L_{23}-3)^2+(L_{30}-b)^2\right]+k_\theta(1-\cos\varphi).
\]

## 2. Explicit equilibrium branch

Let \(d=4-b\) and \(h(b)=\sqrt{9-d^2/4}\). For every \(1<b<3\), set

\[
p_2(b)=\left(\frac{4+b}{2},h(b)\right),\qquad p_3(b)=(b,0).
\]

Then \(L_{12}=L_{23}=3\), \(L_{30}=b\), and \(\varphi=0\). Thus all spring extensions vanish,

\[
\nabla_q\Pi(q_*(b);b)=0,\qquad \Pi(q_*(b);b)=0.
\]

The branch is smooth because \(h(b)>0\) throughout the open interval.

## 3. Full four-coordinate tangent

Define the compatibility vector and positive weight matrix

\[
s(q;b)=\begin{bmatrix}L_{12}-3\\L_{23}-3\\L_{30}-b\\\varphi\end{bmatrix},
\qquad W=\operatorname{diag}(k_a,k_a,k_a,k_\theta).
\]

At the undeformed equilibrium, \(s=0\), so the exact Hessian is

\[
K_t(b)=D_qs(q_*(b);b)^T W D_qs(q_*(b);b)=J^TWJ.
\]

This is the full tangent in \((x_2,y_2,x_3,y_3)\), not a one-mode reduction. The axial geometric-stiffness terms vanish at zero extension.

Direct differentiation gives

\[
\det J=-\frac{d\,h(b)}{9b},\qquad
\det K_t=k_a^3k_\theta\frac{d^2(36-d^2)}{324b^2}.
\]

Since \(1<d<3\), \(1<b<3\), and \(h^2=9-d^2/4>27/4\),

\[
|\det J|>\frac{\sqrt3}{18},\qquad
\boxed{\det K_t>\frac{k_a^3k_\theta}{108}>0.}
\]

Because \(W\succ0\) and \(J\) is invertible, \(K_t\succ0\) on the entire branch. The equilibrium Jacobian is nonsingular; the explicit branch and implicit-function theorem establish regular continuation for every \(1<b<3\).

## 4. Event-set comparison

The associated undeformed rigid-link realization family \((4,3,3,b)\) has \(\Delta_{\rm top}^{\rm rigid}=\{b=2\}\). The elastic model is a different state-space model: its members can stretch. On the selected elastic equilibrium branch,

\[
\boxed{\Delta_{\rm eq}^{\rm branch}=\varnothing,\quad
\Delta_{\rm stab}^{\rm branch}=\varnothing,\quad
\Delta_{\rm top}^{\rm rigid}=\{2\}.}
\]

This is a cross-model comparison, not a claim about all elastic equilibria or the topology of the elastic configuration space.

## 5. Reproducibility

The implementation provides the potential, its four-component gradient, the full \(4\times4\) Hessian including geometric stiffness away from rest, and exact rational determinant certificates. Tests check rational contexts on both sides of and at \(b=2\), positive non-unit stiffnesses, zero-energy equilibrium, tangent symmetry and positive definiteness. Floating-point samples are implementation diagnostics; the factorization and determinant bound are the proof.

## 6. Limitations and next step

This is a planar pin-jointed axial-truss model with three linear axial springs and one grounded torsional spring. It omits bending, distributed frame kinematics, joint rotational flexibility, out-of-plane modes, buckling, imperfections, dynamics, material nonlinearity, failure criteria, and design-code checks. It is not a safety assessment.

The next extension is a geometrically nonlinear planar frame with axial and bending energy, nonzero load continuation, and a certified fold or stability boundary.
