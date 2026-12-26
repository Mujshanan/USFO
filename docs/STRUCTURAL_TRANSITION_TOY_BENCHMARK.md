# Exact semialgebraic benchmark for STS-1

**Benchmark ID:** USFO-STS-TOY-001  
**Status:** exact analytic fixture with rational regression tests.

## Model

Let \(C=(-2,2)\) and
\[
X=\{(x,c)\in\mathbb R\times C:x^2=c\},\qquad \pi(x,c)=c.
\]
Then
\[
X_c=\begin{cases}
\varnothing,&c<0,\\
\{0\},&c=0,\\
\{-\sqrt c,+\sqrt c\},&c>0.
\end{cases}
\]
A connected Hardt partition is \((-2,0),\{0\},(0,2)\). The two open cells have constant fiber types (empty and two points, respectively); the singleton cell has one point. Therefore the partition-relative topological transition set is
\[
\Delta_{\rm top}=\{0\}.
\]

Independently define the mechanical model
\[
F(z,c)=z-c=0,\quad z(c)=c,\quad D_zF=1,
\]
\[
K_t(c)=1-c^2,\qquad h(c)=c+1,\qquad g(c)=c-1.
\]
The equilibrium branch is regular on all of \(C\), so \(\Delta_{\rm eq}=\varnothing\). The scalar symmetric tangent has zero determinant at \(c=\pm1\), so \(\Delta_{\rm stab}=\{-1,1\}\). The declared active-set and limit-state boundaries are \(\Delta_{\rm active}=\{-1\}\) and \(\Delta_{\rm fail}=\{1\}\).

Thus
\[
\Delta_{\rm USFO}=\{-1,0,1\},
\]
with the components retaining their distinct labels:
\[
\Delta_{\rm top}=\{0\},\quad
\Delta_{\rm stab}=\{-1,1\},\quad
\Delta_{\rm active}=\{-1\},\quad
\Delta_{\rm fail}=\{1\},\quad
\Delta_{\rm eq}=\varnothing.
\]

## Exact conclusions

- The realization fiber changes from empty to singleton to two-point at \(c=0\).
- The equilibrium branch exists uniquely and has derivative/Jacobian \(D_zF=1\) throughout the full context interval.
- Tangent inertia is positive on \((-1,1)\), negative on \((-2,-1)\cup(1,2)\), and singular at \(\pm1\).
- The active-set sign changes at \(-1\); the declared limit-state sign changes at \(1\).
- The geometric transition at zero does not coincide with the tangent-stability, active-set, or failure transitions.

All event locations and sample evaluations are exact rational/algebraic consequences of the displayed equations. The implementation uses exact Fraction arithmetic for rational context values. The benchmark is a logical regression fixture for the theorem, not a physical structural model, not a finite-element validation, and not evidence that the selected limit state covers all failure modes.

## Regression tests

The test module checks the three fiber types, regularity of the equilibrium branch, exact event-set separation, tangent inertia on both sides of its singularities, active/failure signs, and context-domain enforcement.
