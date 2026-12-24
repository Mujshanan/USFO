# General finite-framework rigidity-rank stratification benchmark

## Status and scope

This extends the K3 example to a reusable procedure for arbitrary **declared finite simple graph types**. It supplies exact-rational pointwise rigidity-rank calculations for K4, C4 and K2 in the plane, and states the conditional global stratification argument.

It does **not** compute a full Whitney stratification for K4/C4, prove generic rank from finite samples, or claim that rank equivalence is mechanical equivalence.

## 1. Mathematical construction

Fix a finite simple graph \(G=(V,E)\), an ambient dimension \(d\), and a placement \(p:V\to\mathbb R^d\). For each edge \(ij\), the squared-length constraint is

\[
f_{ij}(p)=\|p_i-p_j\|^2-\ell_{ij}^2=0.
\]

The rigidity matrix \(R(G,p)\) is the Jacobian of these constraints with respect to the vertex coordinates. Its row for edge \(ij\) contains \(p_i-p_j\) in the columns of vertex \(i\), \(p_j-p_i\) in the columns of vertex \(j\), and zero elsewhere.

For fixed finite \(G\) and \(d\), every entry of \(R(G,p)\) is polynomial (indeed linear) in placement coordinates. Therefore the locus

\[
\mathcal R_r(G)=\{p:\operatorname{rank}R(G,p)=r\}
\]

is semialgebraic: all \((r+1)\)-minors vanish and at least one \(r\)-minor is nonzero. For \(r=0\), all entries vanish. A finite Whitney stratification can refine these rank layers. The rank layer itself is not assumed to be smooth, connected, or a single stratum.

For a fixed edge-length vector \(\ell\), the realization/configuration fiber adds the polynomial equations \(f_{ij}=0\). It is a different set from the unconstrained placement space and needs its own stratification.

## 2. What the rank tells us

For \(n=|V|\), \(m=|E|\):

\[
\dim(\ker R)=dn-\operatorname{rank}R,
\qquad
\dim(\ker R^\mathsf T)=m-\operatorname{rank}R.
\]

The first is infinitesimal-motion nullity; the second is self-stress dimension. Motion nullity includes rigid-body motions. Do not subtract \(d(d+1)/2\) unless the placement and group action justify that gauge/orbit dimension.

Generic rank is the maximum rank attained on a dense open set for the fixed graph and dimension, but a finite collection of sample placements does not certify that maximum. The code deliberately reports exact pointwise rank only.

## 3. Exact pointwise benchmark results

The accompanying Python utility uses rational Gaussian elimination, avoiding floating-point rank thresholds.

| Graph / placement | Vertices | Edges | Rigidity rank | Self-stress dimension | Infinitesimal-motion nullity |
|---|---:|---:|---:|---:|---:|
| K4, non-collinear sample | 4 | 6 | 5 | 1 | 3 |
| K4, collinear | 4 | 6 | 3 | 3 | 5 |
| C4, square | 4 | 4 | 4 | 0 | 4 |
| C4, collinear | 4 | 4 | 3 | 1 | 5 |
| K2, separated endpoints | 2 | 1 | 1 | 0 | 3 |
| K2, coincident endpoints | 2 | 1 | 0 | 1 | 4 |

These are pointwise calculations. In particular, the row does not assert that the listed sample is the only or representative point of its entire global rank stratum.

## 4. Conditional global stratification for a finite graph registry

Let \(K\) be a finite declared registry of graph/idealization types. For each \(\kappa\in K\), fix \(d_\kappa\), a finite-dimensional placement space, and a finite semialgebraic set of admissibility constraints. Then:

1. The tagged union preserves distinct combinatorial types.
2. For each fixed graph, rigidity-rank layers are semialgebraic by the minor conditions.
3. Fixed-length realization fibers are semialgebraic because their bar constraints are polynomial.
4. Additional active-set and stress-sign predicates can be included only when expressed semialgebraically.
5. Each resulting semialgebraic set admits a finite Whitney stratification; the finite tagged union inherits one componentwise.

This gives existence of a finite stratification under the assumptions, not an automatically computed decomposition. A practical algorithm must use real-algebraic geometry (for example, cylindrical algebraic decomposition or certified decomposition methods), refine cells into connected smooth pieces, and check frontier and Whitney conditions.

For an unbounded collection of finite graphs, the type registry is not finite. Treat it as a countable typed family or impose a finite bound on vertices, dimensions and element types. Do not claim a single finite stratification across all graph sizes.

## 5. Tensegrity extension

The literature directly studies the configuration space \(B_d(G)=(\mathbb R^d)^n\) of tensegrity frameworks and stratifies it by equivalence classes of self-stress fibers, including sign information. Those strata are reported as semialgebraic. This is a particularly relevant precedent for USFO: it links geometric configuration to static stress structure, rather than relying on rigidity rank alone.

A USFO implementation should therefore maintain separate, cross-referenced partitions:
- rigidity-rank layers;
- self-stress dimension layers;
- cable/strut sign-feasibility layers;
- fixed-length realization components;
- constitutive/stability regimes.

They may be refined to a common stratification when all predicates are semialgebraic, but they must not be conflated.

## 6. Proposed global algorithm

1. Fix graph type, ambient dimension, context and constraint idealization.
2. Construct the rigidity matrix and all additional constraint Jacobians.
3. Generate rank conditions from minors; add active-inequality and stress-sign predicates where defined.
4. Compute semialgebraic cells using a certified real-algebraic method.
5. Refine cells into connected smooth strata and verify frontier and Whitney (a)/(b) conditions.
6. Record rigidity rank, self-stress dimension, motion nullity, stabilizer/gauge assumptions and adjacency.
7. Preserve graph/type tags across the finite registry.
8. Add mechanical-preservation claims only through the separate USFO MP-2/MP-3/MP-4 validation protocol.

## 7. Literature and implications

- Asimow & Roth (1979), *The Rigidity of Graphs, II*, DOI [10.1016/0022-247X(79)90108-2](https://doi.org/10.1016/0022-247X(79)90108-2): foundational rigidity and generic-rank framework.
- White & Whiteley, *The Algebraic Geometry of Stresses in Frameworks*, DOI [10.1137/0604049](https://doi.org/10.1137/0604049): algebraic conditions for stresses and infinitesimal motions.
- Doray et al., *Open Problems on Configuration Spaces of Tensegrities*, [article](https://link.springer.com/article/10.1007/s40598-018-0080-7): semialgebraic stratification by self-stress-fiber equivalence; also identifies difficult unresolved combinatorics for larger complete-graph configuration spaces.
- Whiteley, *Matroids and Rigid Structures* (2010), [chapter](https://www.cambridge.org/core/books/abs/matroid-applications/matroids-and-rigid-structures/73DB964BC040C1D3334240B0C9FE43F1): distinction between generic rank and special geometric rank.
- *Computing Circuit Polynomials in the Algebraic Rigidity Matroid*, DOI [10.1137/21M1437986](https://doi.org/10.1137/21M1437986): algebraic rigidity matroids and rank changes at special placements.
- Mnëv (1991), *The Universality Theorem on the Oriented Matroid Stratification of the Space of Real Matrices*, [text](https://www.pdmi.ras.ru/~mnev/MnevUnivStrat.pdf): warning that realization spaces of combinatorial structures can encode very complicated semialgebraic sets. This cautions against assuming a simple universal classification algorithm.

The tensegrity source explicitly notes that the combinatorics of some configuration-space stratifications remain open, including examples such as \(B_2(K_6)\), \(B_3(K_4)\) and \(B_3(K_5)\). This is a reason to present USFO's general procedure as a research programme, not as an already solved computation.

## 8. What this adds to USFO

- General finite graph representation, not only one hand-derived K3 example.
- Exact rational rank computation for representative graph types.
- A theorem-backed reason rank layers are semialgebraic.
- A separation between rank layers and actual Whitney strata.
- A path to combine kinematic rank, self-stress, cable/strut signs and fixed-length realization spaces.
- An explicit complexity boundary for unbounded graph types.

**Next proof target:** compute a certified global stratification and adjacency poset for \(C_4\) or \(K_4\), then extend the same analysis to tensegrity stress-sign fibers. This is materially harder than the pointwise exact-rank benchmark included here.
