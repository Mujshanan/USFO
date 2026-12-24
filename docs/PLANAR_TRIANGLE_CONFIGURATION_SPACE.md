# A4 benchmark: configuration space and rank-changing strata of a planar triangle framework

## Status and scope

This is a finite, exact-arithmetic kinematic benchmark for A4 (stratum well-formedness) in the USFO stratified structural-form proposal. It establishes one tractable stratified shape space; it does **not** establish a universal configuration space for all structures.

The system is the planar bar-and-joint framework K3: three joints and three inextensible bars. Joints are ideal pins. Bar lengths are positive. The benchmark excludes elastic member response, prestress, applied loading, buckling, strength, connection failure, construction and code checks. It is a kinematic rigidity analysis, not a strength or safety assessment.

## 1. Gauge-fixed realization space

Let the bar lengths be:

- a = distance(p1,p2)
- b = distance(p1,p3)
- c = distance(p2,p3)

Remove Euclidean rigid-motion freedom by choosing:

```
p1 = (0,0)
p2 = (a,0)
p3 = (u,v)
a > 0, v >= 0
```

The nonnegative height chooses one representative modulo reflection.

The bar constraints are:

```
u^2 + v^2 = b^2
(u-a)^2 + v^2 = c^2
```

Subtracting gives:

```
u = (a^2 + b^2 - c^2)/(2a)
v^2 = b^2 - u^2
```

Define the total parameterized shape/realization space:

```
D = {(a,b,c) in R^3 : a,b,c > 0 and Delta(a,b,c) >= 0}

Delta = 2(a^2*b^2 + b^2*c^2 + c^2*a^2)
        - (a^4 + b^4 + c^4)
      = 16 * Area^2
      = 4 * a^2 * v^2
```

This is the **total family across varying bar lengths**. For one fixed triple (a,b,c), its congruence-class fiber is a single shape, not a three-dimensional configuration space.

The admissible region is exactly the positive side-length triples satisfying the triangle inequalities. Triples with Delta < 0 are infeasible.

## 2. A disjoint primary stratification

Partition D into four primary strata:

| Stratum | Membership | Dimension | Rigidity rank |
|---|---|---:|---:|
| K3-REG | a,b,c > 0 and Delta > 0 | 3 | 3 |
| K3-DEG-A | a = b+c, b,c > 0 | 2 | 2 |
| K3-DEG-B | b = a+c, a,c > 0 | 2 | 2 |
| K3-DEG-C | c = a+b, a,b > 0 | 2 | 2 |

These sets are pairwise disjoint for strictly positive side lengths and their union is exactly D. The three boundary sheets cannot intersect unless one side length is zero, which is excluded.

The interior is an open 3-dimensional submanifold of R^3. Each boundary sheet is a smooth 2-dimensional submanifold. The decomposition is finite, hence locally finite, and satisfies the frontier condition: each boundary sheet lies in the closure of the interior; no distinct boundary sheet lies in the closure of another.

### Whitney (a) and (b) assessment

For each incident pair consisting of the open interior stratum and a boundary sheet, the tangent space of the higher-dimensional interior stratum is all of R^3. Consequently every limiting tangent space and every limiting secant line is contained in that tangent space. Whitney (a) and Whitney (b) therefore hold trivially for these pairs. The boundary sheets are pairwise disjoint.

**Result:** this elementary side-length shape space admits a finite, disjoint Whitney (b) stratification. This conclusion is specific to the benchmark and its chosen gauge/parameterization. It does not prove that arbitrary USFO realization spaces are Whitney stratifiable.

## 3. Rigidity matrix and rank change

For a planar bar-joint framework, the rigidity matrix has one row per bar. For edge ij, the row places (pi-pj) in the columns of joint i, (pj-pi) in the columns of joint j, and zero elsewhere.

For K3, R is a 3-by-6 matrix. Its nullspace is the space of first-order joint velocities preserving all bar lengths to first order.

- Non-collinear triangles: rank 3. Nullity is 6-3=3, exactly the three planar rigid-body motions.
- Positive-length collinear triangles: rank 2. Nullity is 6-2=4, so there is one additional nontrivial infinitesimal motion after removing the three rigid-body motions.

The rank is constant on each primary stratum and drops at Delta = 0.

## 4. Important singularity: infinitesimal motion is not a finite mechanism

Consider a=5, b=3, c=2, so a=b+c. The gauge-fixed realization is:

```
p1 = (0,0)
p2 = (5,0)
p3 = (3,0)
```

The rigidity matrix has rank 2 and admits one nontrivial infinitesimal transverse velocity.

However, with all three lengths fixed, subtracting the two bar equations fixes u=3, and then:

```
v^2 = b^2 - u^2 = 3^2 - 3^2 = 0
```

Thus v=0 is the only admissible height. There is no finite shape-changing motion.

The second-order obstruction can also be seen directly. Write:

```
u(t) = b + (1/2)*u2*t^2 + o(t^2)
v(t) = v1*t + o(t)
```

The two fixed-length constraints give:

```
b*u2 + v1^2 = 0
-c*u2 + v1^2 = 0
```

Hence:

```
v1^2 * (1/b + 1/c) = 0
```

Since b,c > 0, v1=0: the extra first-order transverse motion cannot extend to a second-order flex. The collinear triangle is infinitesimally flexible but finite rigid (up to congruence).

This is why USFO must not identify a rank drop or infinitesimal mechanism with a finite mechanism without a higher-order or finite-motion analysis.

## 5. Reproducible exact benchmarks

The companion Python implementation uses rational arithmetic for the discriminant and exact Gaussian-elimination rank calculation when the pinned coordinates are rational. For irrational triangle heights, it uses the proved K3 rank characterization by the sign of Delta rather than treating a floating-point approximation as an exact rank certificate.

| Case | Side lengths (a,b,c) | Shape stratum | Rank | Nontrivial infinitesimal motions |
|---|---|---|---:|---:|
| 3-4-5 | (3,4,5) | Interior | 3 | 0 |
| 5-3-2 | (5,3,2) | Boundary a=b+c | 2 | 1 |
| 1-1-3 | (1,1,3) | Infeasible | — | — |

A continuous path a=5, b=3, c(t)=4-2t, 0<=t<=1, approaches the boundary: rank is 3 for t<1, and rank is 2 at t=1. This changes the bar lengths and is a rank-changing boundary transition, not a mechanics-preserving equivalence between fixed designs.

## 6. A4 verdict

**For this benchmark:** a valid disjoint Whitney (b) stratification exists; the rigidity rank is constant on each stratum; the rank-changing boundary is explicit and reproducible.

**For USFO generally:** A4 is only partially discharged. The result demonstrates a method for one small bar-joint family. Larger graphs introduce multiple rank conditions, self-stress, mechanism branches, coincident joints, support constraints and more complicated singular sets. A general theorem requires a declared class of realization spaces and a proof of semialgebraic/analytic structure and stratifiability.

## 7. Implications for the general USFO model

1. Primary mathematical strata must be disjoint. Hybrid/multiple semantic labels belong in a separate annotation or incidence structure.
2. Stratum identity should include the rank/regime invariants used to distinguish it.
3. Infinitesimal rigidity, finite rigidity and second-order rigidity must be separate predicates.
4. A transformation crossing a rank-changing boundary must trigger re-analysis; it is not automatically mechanically preserving.
5. The configuration space must declare whether it is a fixed-length fiber, a parameterized family across lengths, or a space of full placements before quotienting by rigid motions.

## References

- Whiteley, W. (1992), *Matroids and Rigid Structures*, [PDF](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Whiteley%3AMatroids%2BRigidStructures.pdf).
- Schulze, B. & Whiteley, W. (2017), *The Rigidity of Frameworks*, [Handbook chapter](https://www.csun.edu/~ctoth/Handbook/chap61.pdf).
- *Computing Circuit Polynomials in the Algebraic Rigidity Matroid* (2022), [DOI: 10.1137/21M1437986](https://doi.org/10.1137/21M1437986).
- *Stratification of Semialgebraic Sets*, [technical reference](https://lib.physcon.ru/file?id=5ad81e3f9fc9).

These sources support rigidity matrices, configuration-space notions and stratification definitions. The explicit K3 partition and calculations above are derived directly for this benchmark.
