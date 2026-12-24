# Fixed-length planar C4 linkage: a certified configuration-space stratification

## Status and claim boundary

This benchmark studies one fixed-length planar four-bar linkage with cyclic edge lengths
\[
(\ell_{01},\ell_{12},\ell_{23},\ell_{30})=(4,3,3,2).
\]
After quotienting translations and rotations by the gauge \(p_0=(0,0),p_1=(4,0)\), its realization fiber is a one-dimensional semialgebraic subset of \(\mathbb R^4\). It has two smooth one-dimensional regular strata and one singular collinear configuration. The decomposition is Whitney (b).

This is a result for this specific labeled linkage and these exact lengths. It is not a theorem for every four-bar linkage, every graph, three-dimensional frameworks, or mechanical response/stability.

## 1. Gauge-fixed equations

Write \(p_2=(x,y)\) and \(p_3=(u,v)\). The fixed-length equations are
\[
u^2+v^2=4,\quad (x-4)^2+y^2=9,\quad (x-u)^2+(y-v)^2=9.
\]
The first edge length is built into the gauge. The configuration fiber is the common zero set of these three equations in \(\mathbb R^4\).

The two circle centers for \(p_2\) are \(p_1=(4,0)\) and \(p_3=(u,v)\). Their squared separation and intersection height are
\[
D^2=(4-u)^2+v^2=20-8u,\qquad h^2=3^2-D^2/4=4+2u.
\]
Since \(-2\le u\le2\), the circles intersect for every admissible \(p_3\). They are tangent exactly at \((u,v)=(-2,0)\).

Thus there are two distinct configurations for \(p_2\) when \(u>-2\), and one when \(u=-2,v=0\).

## 2. Primary strata

- \(S_0\): the single collinear toggle configuration \((u,v,x,y)=(-2,0,1,0)\).
- \(S_+\), \(S_-\): the two circle-intersection branches over the punctured circle \(u^2+v^2=4\), \((u,v)\ne(-2,0)\).

They are disjoint and cover the fiber. Each regular branch is a smooth one-dimensional semialgebraic submanifold. The singular stratum is a point. Both regular strata have \(S_0\) in their closure.

## 3. Rigidity-rank result

The unrestricted planar C4 rank theorem in the companion benchmark gives rank 4 for every non-collinear placement and rank 3 for every collinear placement, provided cycle edges are nonzero.

For these fixed lengths, the only collinear realization is \(p_0=0,p_1=4,p_2=1,p_3=-2\). This follows from the signed closure equation \(\pm4\pm3\pm3\pm2=0\) together with the gauge. Therefore the full rigidity rank is 4 on \(S_+\cup S_-\) and 3 at \(S_0\). The gauge-fixed constraint Jacobian has rank 3 on the regular branches and rank 2 at the toggle.

## 4. Local branch structure and Whitney (b)

Near the singular point, use \(v\) as a local coordinate on the circle for \(p_3\):
\[
u=-\sqrt{4-v^2}=-2+\frac{v^2}{4}+O(v^4),\qquad
h=\sqrt{4+2u}=\frac{|v|}{\sqrt2}+O(|v|^3).
\]
The midpoint of the circle centers is \(m=((4+u)/2,v/2)\), and a unit normal is \(n=(-v,u-4)/D\). The two intersections are \(p_2=m\pm hn\).

The two smooth local curve branches through the toggle have tangent directions proportional to
\[
(0,1,0,\tfrac12-\tfrac1{\sqrt2}),\qquad
(0,1,0,\tfrac12+\tfrac1{\sqrt2}).
\]
Along every approach to the point on either regular stratum, the secant line converges to the corresponding tangent line, by the first-order expansions. Whitney (a) is automatic for a point stratum; Whitney (b) follows from this tangent/secant agreement. The frontier condition holds, so \(\{S_+,S_-,S_0\}\) is a finite Whitney (b) stratification of this fixed-length fiber.

## 5. Mechanical interpretation and limits

At the toggle all four joints are collinear. The rigidity rank drops by one and a self-stress appears. The linearized constraint system has an additional infinitesimal direction, but the local configuration space remains one-dimensional with two regular branches meeting at a singular toggle. This is a kinematic dead-center transition.

The result does not establish elastic stability, load capacity, prestress stability, buckling resistance, dynamic behavior or safety.

## 6. Reproducibility

The companion Python example provides exact rational feasibility/intersection-state checks and pointwise rigidity-rank calculations. Tests verify the fixed lengths at the toggle, the exact intersection discriminant, and rank 3 at the singular configuration. A non-collinear algebraic sample is checked numerically for geometric residuals and rank 4; it is not used as the proof.

## 7. Consequence for USFO

The unconstrained C4 placement domain and this fixed-length C4 fiber have different stratifications: the former has 8D and 6D strata, while this quotient fiber has two 1D regular branches and one 0D singular toggle. Stratification depends on the constraint set and context; rank layers alone do not specify the complete geometry.
