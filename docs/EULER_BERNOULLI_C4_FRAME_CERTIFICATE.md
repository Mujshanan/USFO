# Euler–Bernoulli C4 frame: exact local stiffness certificate

## Scope and separation from the pin-jointed linkage

This is a separate, rigid-jointed planar frame model built on the same four-node reference geometry as the C4 linkage example. It is **not** a bending regularization of the pin-jointed mechanism: rigid joints impose different kinematics, and the frame's zero-energy configuration set is not the linkage's rigid-realization space. In particular, the linkage topology transition at \(b=2\) is not asserted to be a topology transition of this frame.

The purpose is narrower: give an exact, rationally checkable certificate that the assembled Euler–Bernoulli tangent stiffness is positive definite, with a uniform lower bound on a compact parameter interval.

## Geometry and elements

Let
\[
p_0=(0,0),\quad p_1=(4,0),\quad
p_2=((4+b)/2,h),\quad p_3=(b,0),
\]
where
\[
h^2=9-(4-b)^2/4,\qquad 3/2\le b\le 5/2.
\]
The three deformable frame members are \(p_1p_2\), \(p_2p_3\), and \(p_3p_0\), with lengths \(3,3,b\). Nodes 0 and 1 are fully fixed. Nodes 2 and 3 each have planar frame degrees of freedom \((u,v,\theta)\), giving six free degrees of freedom.

Take \(EA=EI=1\) for each member. For a member of length \(L\), use the standard 2D Euler–Bernoulli local stiffness
\[
k_e=\begin{pmatrix}
1/L&0&0&-1/L&0&0\\
0&12/L^3&6/L^2&0&-12/L^3&6/L^2\\
0&6/L^2&4/L&0&-6/L^2&2/L\\
-1/L&0&0&1/L&0&0\\
0&-12/L^3&-6/L^2&0&12/L^3&-6/L^2\\
0&6/L^2&2/L&0&-6/L^2&4/L
\end{pmatrix}.
\]
Transform each element with the usual orthogonal local-to-global rotation and assemble the free-free matrix \(K(b)\).

## Exact algebraic certificate

Direct assembly and determinant simplification, using \(h^2=9-(4-b)^2/4\), gives
\[
\det K(b)=-\frac{4P(b)}{19683b^5},
\]
where
\[
P(b)=4b^6-31b^5-516b^4+732b^3-3784b^2-33152b-50592.
\]
For \(1<b<3\), the two positive terms satisfy
\[
4b^6+732b^3<4\cdot3^6+732\cdot3^3=22680.
\]
The constant negative term is \(-50592\), and all remaining terms are negative. Hence
\[
P(b)<-27912<0,
\]
so \(\det K(b)>0\) throughout the stated interval.

The assembled trace is
\[
\operatorname{tr}K(b)=\frac{19}{3}+\frac5b+\frac{12}{b^3}.
\]
It is decreasing for \(b>0\), so on \([3/2,5/2]\),
\[
\operatorname{tr}K(b)\le\frac{119}{9}.
\]
Also \(b^5\le(5/2)^5\), and the determinant formula gives
\[
\det K(b)\ge
\frac{4\cdot27912}{19683(5/2)^5}
=\frac{1190912}{20503125}.
\]

The matrix is symmetric. Positive determinant alone does not establish positive definiteness. Here the assembled frame stiffness is a sum of positive-semidefinite element energies. The supported three-member frame has no nonzero zero-energy displacement: zero axial and bending strain on each member forces its displacement to be a rigid-body motion, compatibility at the rigid joints forces these motions to agree, and the two fixed nodes eliminate the remaining global rigid motion. Thus \(K(b)\) is positive definite.

For a positive-definite \(6\times6\) matrix, every eigenvalue is at most its trace. Therefore
\[
\det K=\prod_{i=1}^6\lambda_i
\le\lambda_{\min}(\operatorname{tr}K)^5,
\]
which yields
\[
\boxed{\lambda_{\min}(K(b))\ge
\frac{10718208}{74573551871875}>0.}
\]

## What this certifies—and what it does not

**Certified, conditional on the stated element-assembly identities:** the unloaded linear frame has a unique equilibrium and a uniform positive tangent-stiffness margin on \(b\in[3/2,5/2]\).

**Not certified:** nonlinear finite-rotation behavior, a loaded nonlinear equilibrium branch, response equivalence between different values of \(b\), buckling under prestress, material failure, or the pin-jointed C4 topology. The next substantive extension is to add a declared load and certify the resulting response and its parameter sensitivity, rather than treating a stiffness lower bound as a response-equivalence theorem.

The rational checker in \`examples/euler_bernoulli_c4_certificate.py\` checks the polynomial sign bound and all rational constants in the interval estimate. It does not replace an independent symbolic derivation of the assembled determinant and trace identities.
