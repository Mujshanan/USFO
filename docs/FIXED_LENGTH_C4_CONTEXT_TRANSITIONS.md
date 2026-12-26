# Context transitions in the fixed-length planar C4 family

**Benchmark ID:** USFO-FIXED-LENGTH-C4-CONTEXT-001  
**Version:** 1.0.0  
**Status:** exact geometric classification plus a separate reduced mechanical-mode demonstrator.

## 1. Context-indexed family

Fix the labeled planar cycle and vary only its final edge length:
\[
(\ell_{01},\ell_{12},\ell_{23},\ell_{30})=(4,3,3,b),\qquad b\in(1,3).
\]
Quotient translations and rotations by \(p_0=(0,0)\), \(p_1=(4,0)\). Write
\(p_3=b(\cos\varphi,\sin\varphi)\). The remaining point \(p_2\) is the intersection of two radius-3 circles centered at \(p_1\) and \(p_3\).

The squared center separation and squared intersection height are
\[
D^2=|p_1-p_3|^2=16+b^2-8b\cos\varphi,\qquad
h^2=9-\frac{16+b^2-8b\cos\varphi}{4}.
\]
The centers never coincide for \(b\in(1,3)\), since \(D\ge |4-b|>1\). Feasibility is exactly \(D\le6\), or
\[
\cos\varphi\ge \frac{b^2-20}{8b}.
\]

## 2. Exact configuration-fiber classification

The threshold expression is less than, equal to, or greater than \(-1\) according as \(b<2\), \(b=2\), or \(b>2\).

- **\(1<b<2\):** every \(\varphi\) is feasible and \(h>0\). The two circle-intersection choices remain distinct around the full \(p_3\)-circle. The quotient fiber is two disjoint circles: \(b_0=2,b_1=2\).
- **\(b=2\):** feasibility holds for the full circle, with tangency only at \(\varphi=\pi\), where \(p_3=(-2,0)\) and \(p_2=(1,0)\). The two circle branches meet at the unique all-collinear toggle. The fiber is a bouquet (wedge) of two circles: \(b_0=1,b_1=2\). Its primary Whitney decomposition is the two regular one-dimensional branches plus the toggle point, as proved in the existing fixed-length C4 stratification document.
- **\(2<b<3\):** only the closed arc \(\cos\varphi\ge(b^2-20)/(8b)\) is feasible. It has two endpoints, each a circle tangency. The two intersection sheets join at both endpoints, producing one circle: \(b_0=1,b_1=1\). These endpoint configurations are not all-four-vertex collinear; the full rigidity matrix remains rank four there.

Therefore the exact topological transition locus in length context is
\[
\boxed{\Delta_{\rm top}=\{b=2\}.}
\]
The fiber type changes from two components to one at this parameter, and the singular fiber is the two-circle wedge. This agrees with the known classification of planar quadrilateral-linkage moduli spaces; the derivation here specializes it to this labeled family and supplies the exact threshold.

## 3. Rank diagnostics are not the topology theorem

For a planar C4 placement with all edge vectors nonzero, the full rigidity rank is four at every non-collinear placement and three at every collinear placement. A collinear realization in this family requires a signed closure relation among \(4,3,3,b\). In \(b\in(1,3)\), the only such relation is \(4+b=3+3\), which occurs only at \(b=2\), at the unique toggle
\[
p_0=(0,0),\quad p_1=(4,0),\quad p_2=(1,0),\quad p_3=(-2,0).
\]
Hence the rank-drop context set is also \(\{b=2\}\) for this particular family.

This equality is a result of the independent signed-length and circle-intersection calculations. It is not a general equivalence between rank loss and topology change:
- rigidity rank is a pointwise differential diagnostic;
- fiber topology concerns the global connected components and homology of the entire realization set;
- a rank calculation alone does not count components or identify their global gluing;
- topology may change through mechanisms not represented by a rank drop in a chosen constraint Jacobian.

The implementation stores \(\Delta_{\rm rank}\) and \(\Delta_{\rm top}\) as separate named outputs, even though both equal \(\{2\}\) here.

## 4. Independent mechanical-mode layer

To test separation of geometric and mechanical events, augment the linkage with a declared one-mode elastic brace/actuator model. Its scalar modal coordinate is \(q\), with load parameter \(\lambda\in(0,2)\). Use
\[
\Pi(q;\lambda)=\frac14q^4+\frac12(1-\lambda)q^2.
\]
This is a phenomenological one-mode potential; it is **not** derived from the four rigid-bar constraints or asserted to be a calibrated C4 material model.

Equilibrium and tangent stiffness are
\[
F(q,\lambda)=\partial_q\Pi=q(q^2+1-\lambda),\qquad
K_t(q,\lambda)=\partial_{qq}\Pi=3q^2+1-\lambda.
\]
The equilibrium branches are \(q=0\) for all \(\lambda\), and
\(q=\pm\sqrt{\lambda-1}\) for \(\lambda\ge1\).

On the central branch, \(K_t=1-\lambda\): it is positive for \(\lambda<1\), zero at \(\lambda=1\), and negative for \(\lambda>1\). On the two side branches for \(\lambda>1\), \(K_t=2(\lambda-1)>0\). Thus
\[
\Delta_{\rm eq}=\Delta_{\rm stab}=\{\lambda=1\}
\]
for this modal model.

The combined context is \(C=(1,3)\times(0,2)\), with coordinates \((b,\lambda)\). The event loci are
\[
\Delta_{\rm top}=\{b=2\}\times(0,2),\qquad
\Delta_{\rm eq}=\Delta_{\rm stab}=(1,3)\times\{\lambda=1\}.
\]
They are distinct transverse lines, intersecting at \((2,1)\). Geometry can change with no modal stability event (e.g. \(b=2,\lambda=1/2\)), and modal stability can change with no geometry transition (e.g. \(b=3/2,\lambda=1\)).

This is a constructive counterexample to identifying geometric topology transitions with mechanical stability transitions. It is not evidence about the actual elastic stability of the rigid-bar C4 itself. A mechanically coupled frame/linkage model is a separate benchmark.

## 5. Exact test points and acceptance checks

- \(b=3/2\): two disjoint circles, no rank drop.
- \(b=2\): two-circle wedge, one collinear toggle, rank drop.
- \(b=5/2\): one circle, no all-collinear placement, rank four.
- \(\lambda=1/2,1,3/2\): stable central branch, degenerate pitchfork, unstable central branch plus two stable side branches.

All context thresholds and event comparisons are exact rational comparisons. Square-root branch values are represented symbolically; no floating-point root estimate is needed.

## 6. Limitations and next mechanical benchmark

This family certifies the topology of one exact planar linkage family and demonstrates that topology and a separately declared modal stability event need not coincide. It does not establish MP-2/MP-3/MP-4 preservation, load-bearing capacity, physical sensor observability, or the stability of a bar-and-joint C4 under a specified material/load model.

The next coupled mechanical test is a shallow two-bar arch with axial elastic energy, a load-controlled equilibrium branch, and an independently evaluated tangent stiffness. Its fold point should be isolated by an exact algebraic equation and rational interval enclosure, not by plotting or finite sampling alone.

## 7. Literature

Khimshiashvili, G. and Siersma, D., “Cross-ratios of quadrilateral linkages,” *Journal of Singularities* 13 (2015), 159–168, DOI: 10.5427/jsing.2015.13h. The paper records planar quadrilateral moduli-space types including a circle, two disjoint circles, and a bouquet of two circles, and discusses degenerate aligned cases.
