# Layered constraint-manifold formulation for finite-dimensional structural models

## Status and scope

This is a proposed USFO application of standard finite-dimensional constraint-manifold theory. It is not a new universal theory. It applies directly to finite discrete models and to discretized continuum models when the chosen state, constitutive laws, constraints and active-set branches are finite-dimensional and sufficiently smooth.

The formulation separates balance, model declaration, local regularity and engineering verdicts. It does not establish global path connectivity, stability, serviceability, safety or continuum convergence.

## Layer 1 — Balance

For every admissible sub-body B, linear and angular momentum balance are

\[
\sum \mathbf F_{\mathrm{ext}} = \frac{d\mathbf P}{dt},
\qquad
\sum \mathbf M_{O,\mathrm{ext}} = \frac{d\mathbf H_O}{dt},
\]

where O is a fixed spatial point, P is linear momentum and H_O is angular momentum about O. The sums must include all external actions on the selected sub-body, including contact and support reactions and distributed actions represented by their resultants. Internal actions cancel only when the selected free-body boundary and action-reaction pairs are consistently defined.

For a static model, the right-hand sides vanish. In a discrete or discretized model, these balances become finite sets of nodal or generalized equations. The balance equations are foundational mechanics, not a claim that every structural model has the same number or type of equations.

## Layer 2 — Class declaration

A finite-dimensional structural class is declared by

\[
\mathcal S=(Z,\Theta,F,g),
\]

with state \(z\in Z\subseteq\mathbb R^n\), context \(\theta\in\Theta\), equality map \(F:Z\times\Theta\to\mathbb R^k\), and inequality map \(g:Z\times\Theta\to\mathbb R^q\). The context records the relevant loads, materials, supports, state/branch, and analysis idealization.

For fixed \(\theta\), the admissible set is

\[
M_\theta=\{z:F(z,\theta)=0,\ g(z,\theta)\geq0\}.
\]

The entries of z may include coordinates, rotations, internal forces, stresses, strains, prestress variables, plastic variables, contact multipliers and other declared state variables. Equality equations may represent balance, compatibility, constitutive relations, constraints or prescribed data. Inequalities may represent unilateral contact, tension-only cable feasibility, capacity bounds or other one-sided limits.

The sign convention \(g\geq0\) is fixed for this specification. Every model must document its convention and units.

## Layer 3 — Local regularity

Fix \((z,\theta)\) and let \(A(z,\theta)=\{i:g_i(z,\theta)=0\}\) be the active inequality set. Let \(r=|A|\). Assume F and g are continuously differentiable near z.

**Regularity theorem (full-row-rank sufficient condition).** If the Jacobian with respect to z of the stacked map

\[
H_A(z,\theta)=(F(z,\theta),g_A(z,\theta))
\]

has full row rank \(k+r\) at z, then, in a sufficiently small neighbourhood of z, \(M_\theta\) is a smooth manifold with corners of dimension \(n-k\). The active constraints define \(r\) independent boundary faces; their common active face has codimension r and dimension \(n-k-r\). Inactive inequalities remain strictly positive in a sufficiently small neighbourhood.

**Proof.** Full row rank permits selection of \(k+r\) state coordinates for which the corresponding Jacobian minor is nonsingular. The inverse/implicit function theorem supplies local coordinates consisting of the constraint values and the remaining \(n-k-r\) coordinates. In these coordinates, the equality constraints set the first k coordinates to zero and the active inequalities restrict the next r coordinates to the nonnegative orthant. Inactive inequalities remain positive by continuity. Thus the admissible set is locally an orthant times an open subset of \(\mathbb R^{n-k-r}\), a manifold with corners of dimension \(n-k\). The common active face has dimension \(n-k-r\). ∎

**Important qualification.** Full row rank is sufficient, not necessary, for the admissible set to be a manifold with corners. If the test fails, the verdict is unresolved; it does not prove that the set is singular or non-manifold. A locally independent equation basis or a constant-rank argument may sometimes establish regularity despite redundant equations. At singular constraint levels, the Jacobian kernel can be strictly larger than the tangent space of the actual level set.

## Verdict rule

- **Regular:** z is admissible and the equality/active-inequality Jacobian has full row rank.
- **Unresolved:** z is admissible but the sufficient rank test fails. Apply local algebraic, constant-rank, stratification or direct geometric analysis.
- **Inadmissible:** an equality residual is nonzero or an inequality is violated.

"Regular" is a local geometric verdict only. It does not mean safe, stable, serviceable, code-compliant or structurally adequate. Stability, serviceability, strength, fatigue, robustness and failure require separate checks.

## Branching and switching

Contact, plasticity, friction, cable slackening and other complementarity models are not represented by one smooth branch without additional assumptions. Declare each active-set or constitutive branch separately, derive its smooth equations and inequalities, and analyse switching loci where branch conditions change. At switching points, use a stratified or hybrid-state description; do not apply the smooth theorem across a nonsmooth switch without proof.

## K4 flattening benchmark

The repository's K4 framework is the first test because its exact rigidity rank changes under flattening. Take

\[
p_0=(0,0),\quad p_1=(1,0),\quad
p_2=(2,t),\quad p_3=(3,2t),\quad t\geq0.
\]

The six squared edge lengths are

\[
(1,\ 4+t^2,\ 9+4t^2,\ 1+t^2,\ 4+4t^2,\ 1+t^2)
\]

in edge order \((01,02,03,12,13,23)\). Thus this is a path through a family of contexts with changing prescribed lengths; it is **not** a motion within one fixed-length K4 fibre.

At \(t=1\), the placement is non-collinear and the exact rigidity rank is 5, with one self-stress. At \(t=0\), it is collinear and the exact rigidity rank is 3, with three independent self-stresses. In both cases the raw six-equation Jacobian fails the full-row-rank test because it has six rows but rank below six. This is not a contradiction: the criterion is sufficient, and K4's six distance equations are redundant.

The fixed-length fibre at \(t=0\) can be analysed directly. Its complete pairwise distances force the four labeled vertices to lie on a line with successive separations \(1,1,1\). Every realization is obtained by arbitrary translation and a unit direction vector in the plane. The fibre is therefore \(\mathbb R^2\times S^1\), a smooth 3-dimensional Euclidean congruence orbit. Nevertheless, the derivative of the six squared-distance equations has rank 3, so its linearized kernel has dimension \(8-3=5\), larger than the actual fibre tangent dimension 3. The extra two linearized directions are obstructed at higher order; they are not finite mechanisms.

This is the key K4 lesson: **rank deficiency of a chosen constraint representation does not by itself prove that the admissible set is singular.** It can reflect redundant equations and a singular level of the constraint map. The verdict rule correctly returns unresolved, after which the exact fibre is analysed independently.

## What this adds to USFO

1. A finite-dimensional, context-bound constraint declaration.
2. A precise sufficient regularity criterion with the correct manifold-with-corners dimension convention.
3. An explicit unresolved state for failed rank tests.
4. Branch-wise treatment of complementarity and switching.
5. A K4 example distinguishing Jacobian rank, linearized motions and actual realization-fibre geometry.

## Boundaries

- No global path between two designs is implied.
- No infinite-dimensional continuum theorem is claimed.
- A discretization does not by itself prove convergence to a continuum model.
- No MP-2/MP-3/MP-4 mechanical preservation follows from this local geometric result.
- The K4 flattening family changes its prescribed edge lengths; it is not a fixed-context mechanism.
