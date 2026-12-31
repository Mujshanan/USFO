# Deformable C4: exact equilibrium and tangent-stability certificate

**Benchmark ID:** USFO-C4-AXIAL-ROTATIONAL-001  
**Status:** exact reduced finite-dimensional elastic-frame benchmark; not a continuum beam or code-compliance model.

## 1. Purpose and scope

This benchmark replaces the rigid-link-only mechanical illustration with a member-deformable four-member planar linkage. The four members have axial compliance; a grounded rotational spring regularizes the one-degree-of-freedom linkage mechanism. The model is intentionally minimal and fully specified so that equilibrium and tangent stiffness can be checked exactly.

It is a planar pin-jointed axial-member model with one grounded torsional spring. It does **not** include member bending stiffness, distributed loads, shear deformation, out-of-plane modes, imperfections, material yielding, or design-code checks. It must not be described as a full Euler–Bernoulli frame model.

The rigid zero-extension geometry is the same labeled C4 family
\[
(\ell_{01},\ell_{12},\ell_{23},\ell_{30})=(4,3,3,b),\qquad 1<b<3.
\]
The geometric realization fiber has two circle components for \(b<2\), a two-circle wedge at \(b=2\), and one circle for \(b>2\). Thus the exact rigid-geometric topology transition is \(\Delta_{top}=\{2\}\).

## 2. Coordinates and reference branch

Fix
\[
p_0=(0,0),\qquad p_1=(4,0),
\]
and use the four free nodal coordinates
\[
q=(x_2,y_2,x_3,y_3)\in\mathbb R^4.
\]
For every \(b\in(1,3)\), select the upper, zero-crank-angle reference placement
\[
p_3(b)=(b,0),\qquad
p_2(b)=\left(\frac{4+b}{2},h(b)\right),
\]
where
\[
h(b)=\sqrt{9-\frac{(4-b)^2}{4}}>0.
\]
It satisfies all three free-member rest-length equations:
\[
|p_1-p_2|=3,\quad |p_2-p_3|=3,\quad |p_3-p_0|=b.
\]
The fixed support edge \(p_0p_1\) has length 4 and is not a free coordinate.

The selected reference branch is therefore
\[
q_0(b)=\left(\frac{4+b}{2},h(b),b,0\right).
\]

## 3. Elastic potential and equilibrium

Let \(k_a>0\) be the common axial stiffness and \(k_\theta>0\) the grounded rotational-spring stiffness. Define member lengths
\[
L_1(q)=|p_2-p_1|,\quad
L_2(q)=|p_3-p_2|,\quad
L_3(q)=|p_3-p_0|.
\]
The angle of member 30 from the positive horizontal is
\[
\varphi(q)=\operatorname{atan2}(y_3,x_3).
\]
On the local chart \(x_3>0\), the total potential is
\[
\Pi(q;b)=\frac{k_a}{2}\left[(L_1-3)^2+(L_2-3)^2+(L_3-b)^2\right]
+k_\theta(1-\cos\varphi).
\]
The equilibrium equations are \(\nabla_q\Pi=0\).

At \(q=q_0(b)\), all three axial residuals vanish and \(\varphi=0\). Therefore
\[
\boxed{\nabla_q\Pi(q_0(b);b)=0\quad\text{for every }b\in(1,3).}
\]
This is an exact equilibrium branch, not a numerical continuation observation.

## 4. Tangent stiffness

At a zero-residual spring configuration, the Hessian is the sum of the axial compatibility Gram matrix and the rotational-spring contribution:
\[
K_t(q_0(b);b)=k_a J(b)^T J(b)
+\frac{k_\theta}{b^2}e_4e_4^T,
\]
where \(e_4=(0,0,0,1)^T\), and
\[
J(b)=
\begin{pmatrix}
(b-4)/6 & h/3 & 0 & 0\\
(4-b)/6 & h/3 & (b-4)/6 & -h/3\\
0&0&1&0
\end{pmatrix}.
\]
The rows are the gradients of \(L_1,L_2,L_3\) with respect to \(q\), evaluated at \(q_0(b)\).

The matrix is positive semidefinite by construction. Its determinant simplifies exactly to
\[
\boxed{
\det K_t=
\frac{k_a^3 k_\theta(10-b)(4-b)^2(b+2)}{324b^2}.
}
\]
For \(1<b<3\), every factor is strictly positive. In particular, \(4-b>1\). Hence
\[
\boxed{K_t(q_0(b);b)\succ0\quad(1<b<3).}
\]
The selected equilibrium is a strict local minimum and is locally regular throughout the full declared interval, including at \(b=2\).

This is a local stability statement for the specified four-coordinate elastic model. It is not a claim of global stability or physical safety.

## 5. Uniform quantitative certificate around the topology transition

For the normalized benchmark \(k_a=k_\theta=1\), restrict to
\[
b\in[3/2,5/2].
\]
The determinant is
\[
d(b)=\frac{(10-b)(4-b)^2(b+2)}{324b^2}.
\]
Its derivative is
\[
d'(b)=
-\frac{(b-4)(b^3-4b^2-16b-80)}{162b^3}<0
\quad\text{on }[3/2,5/2],
\]
so
\[
\det K_t\ge d(5/2)=3/80.
\]
The trace is
\[
\operatorname{tr}K_t=4+\frac1{b^2}\le\frac{40}{9}.
\]
For a positive-definite 4-by-4 matrix, \(K_t\) is a 4-by-4 matrix. The general eigenvalue estimate used here is
\[
\lambda_{\min}(K_t)\ge\frac{\det K_t}{(\operatorname{tr}K_t)^3},
\]
because the other three positive eigenvalues are each bounded above by the trace. Therefore
\[
\boxed{
\lambda_{\min}(K_t)\ge
\frac{3/80}{(40/9)^3}
=\frac{2187}{5120000}>0
}
\]
uniformly on the transition neighborhood.

This bound is conservative but exact and sufficient. It is deliberately not replaced by a floating-point eigenvalue estimate.

## 6. Certified sensitivity of the reference configuration

The reference branch derivative is
\[
q_0'(b)=\left(\frac12,\frac{4-b}{4h(b)},1,0\right).
\]
On \([3/2,5/2]\),
\[
h(b)^2\ge\frac{119}{16},\qquad
\left|\frac{4-b}{4h(b)}\right|
\le\frac{5}{2\sqrt{119}}.
\]
Consequently,
\[
\boxed{\|q_0'(b)\|_2\le\sqrt{\frac{155}{119}}.}
\]
For any \(b,b'\) in this interval,
\[
\|q_0(b)-q_0(b')\|_2
\le\sqrt{\frac{155}{119}}|b-b'|.
\]
This certifies geometric reference-branch sensitivity. It is **not** yet a loaded response-equivalence certificate: the latter requires a declared load domain and uniform bounds on the loaded equilibrium branch and response map.

## 7. Separation result

The rigid zero-extension realization fiber changes topology at \(b=2\), while the selected elastic equilibrium branch satisfies
\[
\nabla_q\Pi(q_0(b);b)=0,\qquad
K_t(q_0(b);b)\succ0
\]
on both sides and at the transition.

Thus the model supplies a mechanically coupled, member-deformable counterexample to identifying a global geometric topology transition with loss of local equilibrium regularity or local tangent stability on a selected branch.

The scope is precise:
- geometric topology is that of the rigid zero-extension C4 realization fiber;
- mechanical equilibrium and stability are those of the stated axial-spring plus grounded-rotational-spring energy;
- the selected branch is \(q_0(b)\);
- no statement is made about every equilibrium branch.

## 8. Verification status and next obligations

**Established analytically in this benchmark**
- exact reference geometry and member rest lengths;
- exact zero residual and equilibrium on the selected branch;
- exact tangent-stiffness factorization;
- exact positive determinant for \(1<b<3\);
- exact uniform positive lower bound on the smallest tangent eigenvalue over \([3/2,5/2]\);
- exact Lipschitz bound for the reference configuration.

**Not established**
- bending-deformable beam/frame behaviour;
- loaded equilibrium continuation;
- uniform response equivalence under nonzero loads;
- global uniqueness or global stability;
- failure, buckling, yield, fatigue, or code-compliance equivalence;
- physical validation against a finite-element or experimental model.

The next extension should add a consistent beam-element bending energy or rotational member deformation, then certify a loaded equilibrium branch using interval bounds. Do not upgrade this benchmark to MP-3 or MP-4 on the basis of the unloaded reference-branch result alone.
