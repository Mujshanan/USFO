# Exact fold continuation for a symmetric two-bar shallow arch

**Benchmark ID:** USFO-SHALLOW-ARCH-FOLD-001  
**Version:** 1.0.0  
**Status:** exact reduced elastic model, algebraic fold condition, and rational interval certificates.

## 1. Model

Two identical pin-jointed bars connect supports \((-a,0)\), \((a,0)\) to an apex \((0,y)\). Set
\[
a=4,\quad y_0=3,\quad L_0=\sqrt{a^2+y_0^2}=5,\quad EA=1.
\]
The stress-free bar length is \(L_0\); the current bar length is \(L(y)=\sqrt{16+y^2}\). Each bar has axial energy \(\frac{EA}{2L_0}(L-L_0)^2\), so the total internal energy is
\[
U(y)=\frac{(L(y)-5)^2}{5}.
\]
A positive load \(P\) acts downward, and \(y\) is positive upward. The total potential is
\[
\Pi(y;P)=\frac{(L(y)-5)^2}{5}+Py.
\]
This is a symmetric two-bar axial-truss arch with rigid supports and no bending stiffness, self-weight, imperfections, or material nonlinearity. It is a finite-dimensional mechanical benchmark, not a design model.

## 2. Equilibrium and tangent stiffness

The equilibrium equation is
\[
F(y,P)=\partial_y\Pi=P+\frac{2(L-5)y}{5L}=0.
\]
Equivalently,
\[
P(y)=\frac{2y(5-L(y))}{5L(y)},\qquad 0<y<3.
\]
The tangent stiffness is
\[
K(y)=\partial_yF
=\frac25\left[\frac{y^2}{L^2}+\frac{(L-5)16}{L^3}\right]
=\boxed{\frac25\frac{L^3-80}{L^3}}.
\]
Since \(L(y)\) is strictly increasing for \(y>0\), \(K\) has exactly one zero on \((0,3)\), determined by
\[
L_*^3=80,\qquad y_*^2=L_*^2-16.
\]
Thus \(L_*=\sqrt[3]{80}\) and \(y_*=\sqrt{80^{2/3}-16}\). The tangent is negative below \(y_*\), zero at \(y_*\), and positive above \(y_*\).

Differentiating gives \(P'(y)=-K(y)\). Therefore \(P(y)\) increases from zero to one strict maximum \(P_*=P(y_*)\), then decreases to zero at \(y=3\). For each \(0<P<P_*\), there are exactly two positive-height equilibria: the lower branch has negative tangent stiffness and is unstable in this one-coordinate conservative model; the upper branch has positive tangent stiffness and is locally stable. At \(P=P_*\), the branches coalesce in a fold. For \(P>P_*\), there is no equilibrium with \(0<y<3\).

The fold is nondegenerate:
\[
F(y_*,P_*)=0,\quad F_y(y_*,P_*)=0,\quad
F_P=1,\quad F_{yy}=K_y=\frac{96y_*}{L_*^5}>0.
\]

## 3. Rational interval certificate

The implementation proves using integer/rational arithmetic:
\[
4.3088<L_*<4.3089,\qquad
1.601<y_*<1.6022,
\]
\[
\frac{11064511}{107722500}<P_*<
\frac{865188}{8415625},
\qquad 0.1027<P_*<0.1029.
\]
No floating-point root solver is used to certify the fold.

## 4. Two-branch continuation witness

At the rational load \(P=1/10\), the exact squared equilibrium polynomial is
\[
H(y,P)=(5P+2y)^2(16+y^2)-100y^2.
\]
For \(P>0,y>0\), the unsquared equation is equivalent to \(H(y,P)=0\), because both sides of
\[
(5P+2y)\sqrt{16+y^2}=10y
\]
are positive.

Exact rational signs isolate one root in each interval:
\[
1.3681<y_{\rm lower}<1.3682,\qquad
1.8323<y_{\rm upper}<1.8324.
\]
The first lies below \(y_*\) and has negative tangent; the second lies above \(y_*\) and has positive tangent. These are certified sign brackets, not decimal approximations to solver roots.

Since \(P_*>0.1027\), the load \(0.1\) is below the fold. Since \(P_*<0.1029<0.103\), the positive-height branch has no equilibrium at \(P=0.103\).

## 5. Relation to STS-1

For this mechanical context, the equilibrium-singular and tangent-stability transition is the fold locus \(F=0,F_y=0\). In the scalar model the two coincide because the tangent is exactly the state derivative of the equilibrium equation. This does not make geometric realization topology and mechanical stability equivalent: the C4 family has its geometric transition at \(b=2\), while the shallow arch has a load-controlled fold at \(P=P_*\). These are different context coordinates and different event predicates.

The branch result is scoped to \(0<y<3\). It does not cover negative-height equilibria, out-of-plane modes, bar buckling, joint flexibility, imperfections, or dynamic response.

## 6. Reproducibility

The Python module uses exact Fraction arithmetic for all rational comparisons and interval endpoints. It checks the fold equation, rational enclosures for \(L_*,y_*,P_*\), exact tangent signs at rational heights, and sign-changing rational brackets for both equilibria at \(P=1/10\). No floating-point continuation or finite sampling is used as the fold proof.
