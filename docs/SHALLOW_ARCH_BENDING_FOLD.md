# Geometrically Nonlinear Two-Bar Arch with Axial and Bending Energy

**Benchmark ID:** USFO-ARCH-AXIAL-HINGE-001  
**Status:** exact rationally enclosed simple fold in a symmetric one-coordinate arch reduction.

## 1. Model

Two equal axial members connect fixed supports \((-4,0)\), \((4,0)\) to an apex \((0,y)\), with \(0<y<3\). The stress-free rise is \(y_0=3\), natural member length is \(5\), and \(EA=1\).

The model includes axial extension energy and a lumped rotational bending spring at the apex. The included angle is

\[
\alpha(y)=2\arctan(4/y),\qquad \alpha_0=\alpha(3).
\]

With bending stiffness \(k_b=1/10\), the internal energy is

\[
U(y)=\frac{(\sqrt{16+y^2}-5)^2}{5}
+\frac{k_b}{2}\big(\alpha(y)-\alpha_0\big)^2.
\]

A positive downward load \(P\) gives total potential \(\Pi(y;P)=U(y)+Py\). Equilibrium is \(F=U'(y)+P=0\), and the symmetric-mode tangent is \(K=U''(y)\).

## 2. Closed-form derivatives

Let \(L=\sqrt{16+y^2}\), \(\delta=\alpha(y)-\alpha_0\). Then

\[
\alpha'=-\frac8{y^2+16},\quad
\alpha''=\frac{16y}{(y^2+16)^2},\quad
\alpha'''=\frac{16(16-3y^2)}{(y^2+16)^3}.
\]

The equilibrium load curve is

\[
P(y)=\frac{2y(5-L)}{5L}-k_b\delta\alpha'.
\]

The tangent is

\[
K(y)=\frac25\left[\frac{y^2}{L^2}+\frac{16(L-5)}{L^3}\right]
+k_b\left[(\alpha')^2+\delta\alpha''\right].
\]

Its derivative is

\[
K'(y)=\frac{96y}{L^5}
+k_b\left[3\alpha'\alpha''+\delta\alpha'''\right].
\]

## 3. Exact rational fold enclosure

A rational alternating-series enclosure for
\(\delta=2(\arctan(3/4)-\arctan(y/4))\), together with rational square-root bounds, certifies

\[
\frac{135925}{100000}<y_*<
\frac{135926}{100000},
\]

with

\[
K(135925/100000)<0,\qquad
K(135926/100000)>0.
\]

On this bracket, \(L<4.23\), \(|\alpha'|<0.45\), \(0<\alpha''<0.07\), and \(\alpha'''>0,\delta>0\). Therefore

\[
K'(y)>
\frac{96(1.35)}{4.23^5}
-0.1(3)(0.45)(0.07)>0.08.
\]

The load at the fold is enclosed by

\[
0.12810<P_*<0.12812.
\]

Since \(F_P=1\), \(F_y=K=0\), and \(F_{yy}=K'(y_*)>0.08\), this is a nondegenerate simple fold. The load curve has a strict local maximum, and the symmetric-mode tangent changes sign across the fold.

## 4. Interpretation and scope

The result adds bending energy and nonzero-load continuation to the axial-only arch benchmark. The fold is certified for the declared symmetric one-coordinate mode. Positive tangent means local stability in that mode; negative tangent means instability in that mode.

The apex bending is represented by a lumped rotational spring. This is not a distributed Euler-Bernoulli frame element, not a full multi-mode frame stability analysis, and not a design or safety assessment. It omits out-of-plane modes, member buckling, imperfections, joint flexibility beyond the declared hinge spring, dynamics, and material nonlinearity.

The exact implementation and tests are in examples/shallow_arch_bending_fold.py and tests/test_shallow_arch_bending_fold.py. Floating-point values are diagnostics; the fold bracket and nondegeneracy bounds are rational certificates.
