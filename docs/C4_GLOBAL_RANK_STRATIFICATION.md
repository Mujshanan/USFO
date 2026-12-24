# Certified global rank stratification for a restricted planar C4 framework space

## Scope and claim boundary

This benchmark gives a complete two-primary-locus Whitney (b) decomposition for the **unconstrained placement space** of one fixed planar cycle graph C4, restricted to placements with all four cycle edges nonzero.

It is not a fixed-edge-length configuration fiber, not a tensegrity sign stratification, and not a mechanical-equivalence result. It does not generalize automatically to arbitrary graphs.

## 1. Domain and rigidity matrix

Let C4 have labeled vertices p0,p1,p2,p3 in R2 and edges (0,1),(1,2),(2,3),(3,0). Define

\[
U=\{(p_0,p_1,p_2,p_3)\in(\mathbb R^2)^4:
p_i\ne p_{i+1}\text{ for }i\pmod 4\}.
\]

This is an open semialgebraic subset of R8. No edge lengths are fixed. The rigidity matrix R(C4,p) is the 4 by 8 Jacobian of the four squared-edge-length functions.

## 2. The two primary rank loci

Let L be the collinear-placement subset of U:

\[
L=\{p\in U:\operatorname{rank}
[p_1-p_0\;p_2-p_0\;p_3-p_0]=1\}.
\]

The rank-one condition is equivalent to vanishing of all 2 by 2 minors of this 2 by 3 difference matrix. Because U excludes adjacent coincidences, the difference matrix is nonzero on L; rank is exactly one.

Define:
- C4-NC = U minus L (non-collinear placements).
- C4-COL = L (collinear placements with every cycle edge nonzero).

These are disjoint and partition U.

## 3. Rigidity-rank theorem

**Theorem.** For every p in U,

\[
\operatorname{rank}R(C_4,p)=
\begin{cases}
4,&p\in C4\text{-}NC,\\
3,&p\in C4\text{-}COL.
\end{cases}
\]

**Proof.** A self-stress is a vector of edge weights \(\omega_i\) in the left kernel of R. At vertex i, equilibrium is

\[
\omega_{i-1}(p_{i-1}-p_i)+
\omega_i(p_{i+1}-p_i)=0.
\]

If the two incident edge vectors at any vertex are linearly independent, both adjacent stress coefficients vanish. Since every edge vector is nonzero, the equilibrium equations then propagate around the cycle and force all four coefficients to vanish. Therefore a nonzero self-stress can exist only if the two incident edge vectors are dependent at every vertex. With all four edges nonzero, this means all four vertices lie on one line.

Conversely, for four collinear points with consecutive points distinct, write their scalar coordinates along that line as x0,...,x3. The equilibrium equations reduce to a cyclic system

\[
\omega_{i-1}(x_{i-1}-x_i)+
\omega_i(x_{i+1}-x_i)=0.
\]

It has a nonzero solution: choose one nonzero coefficient and propagate around the cycle; consistency follows because the product of the four successive ratios telescopes to one. Since each difference is nonzero, the solution is well-defined. The stress space is one-dimensional: any one coefficient determines all the others. Thus the left-kernel dimension is zero off L and one on L. With four rows, rank is respectively four and three. QED.

## 4. Whitney (b) decomposition

The set L is the rank-one locus of a 2 by 3 matrix, with the zero matrix excluded. The rank-exactly-one matrices form a smooth semialgebraic submanifold of dimension 2+3-1=4. Adding the free translation p0 in R2 gives dim(L)=6. U has dimension 8, so L has codimension two.

C4-NC is open in U and therefore a smooth 8-dimensional manifold. L is closed in U. The frontier condition holds: L is contained in the closure of C4-NC, and there are no other primary rank loci.

For the only incident pair (C4-NC,L), the tangent space of the open locus is all of R8 at every point. Every limiting tangent space and every limiting secant line is therefore contained in it. Whitney (a) and (b) hold.

Thus {C4-NC,C4-COL} is a finite Whitney (b) decomposition of U. Some definitions require each stratum to be connected; under that convention, split these semialgebraic loci into their finitely many connected components. The componentwise decomposition retains the same smoothness, frontier and Whitney properties.

This argument depends on using the **unconstrained placement space** U. If fixed edge lengths are imposed, the realization fiber is a different semialgebraic set and requires a new stratification analysis.

## 5. Exact pointwise checks

The companion tests use rational placements and exact Gaussian elimination. They verify:
- a non-collinear square has rank 4;
- a non-collinear perturbed quadrilateral has rank 4;
- a collinear placement with four distinct consecutive points has rank 3;
- a second collinear ordering also has rank 3;
- adjacent coincident points are rejected by the production domain validator in `examples/c4_global_rank_stratification.py`.

These tests are consistency checks for the theorem, not the proof itself.

## 6. Mechanical interpretation limits

The rank drop corresponds to one independent self-stress and one fewer independent first-order constraint. It does not by itself establish a finite mechanism, elastic stability, prestress stability, load-bearing capacity or failure resistance. The benchmark is kinematic and load-free.

## 7. Consequence for USFO

This is a complete global Whitney-stratification result for one restricted finite-framework placement space. It demonstrates that the general finite-framework programme can produce more than pointwise rank samples. The next extension should add fixed-length fibers and then tensegrity cable/strut stress-sign feasibility; those are distinct stratifications and must not be inferred from this result.
