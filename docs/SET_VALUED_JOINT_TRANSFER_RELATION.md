# Set-Valued Joint Transfer Relation

**Research ID:** USFO-JTR-001  
**Status:** Finite-dimensional equilibrium decomposition with explicit algorithmic limits. Not a constitutive model of a joint and not, by itself, proof of a physical load path.

## 1. Definition

Each incident port is represented by a finite-dimensional vector of force resultants or a wrench, all expressed in a common basis and about one common reference point. Supported conventions are:
- planar force-only: (Fx,Fy) in R^2;
- planar wrench: (Fx,Fy,Mz) in R^3;
- spatial wrench: (Fx,Fy,Fz,Mx,My,Mz) in R^6.

A nonzero external joint force or wrench is represented as an additional port. For port vectors w_i, joint resultant equilibrium is
\[
\sum_i w_i=0.
\]
A subset B is balanced when
\[
\sum_{i\in B}w_i=0.
\]
It is inclusion-minimal if no nonempty proper subset is balanced. A joint decomposition is a partition of all ports into inclusion-minimal balanced blocks:
\[
\mathfrak J_c(w)=\{\mathcal P: \mathcal P\text{ partitions all ports into inclusion-minimal balanced blocks}\}.
\]
The result is a set of force/moment groups, not a unique physical trajectory. A balanced block may be multi-way.

## 2. Existence of a minimal-block partition

**Proposition (finite balanced partition).** If the finite set of declared port vectors has zero total resultant, then at least one partition into inclusion-minimal balanced blocks exists.

*Proof.* If the full port set is inclusion-minimal balanced, it is already such a partition. Otherwise it contains a nonempty proper balanced subset B. Its complement is also balanced because the total resultant and the resultant of B are both zero. Apply the same argument recursively to B and its complement. Each split strictly reduces finite set cardinality, so the process terminates in inclusion-minimal balanced blocks. This establishes existence, not uniqueness.

The proposition is exact over the stated vectors. The implementation uses floating-point tolerance, so near-balance can change the combinatorial result. It is not an exact-arithmetic certificate.

## 3. Status semantics

- UNIQUE: exactly one minimal-balanced-block partition.
- MULTIPLE: more than one partition.
- UNRESOLVED: zero-force port, resource cap, or no complete partition under the numerical algorithm.
- INFEASIBLE: total declared force/wrench resultant does not satisfy equilibrium within tolerance.

INFEASIBLE is relative to the declared port set and included force/moment components. It does not establish physical impossibility if a support, couple, distributed traction, or other port was omitted. UNIQUE means unique under this equilibrium-only grouping rule, not a unique constitutive, continuum, or experimentally observable load path.

## 4. Benchmarks

- Central merge–split truss: unique planar force partition {{a,e},{b,d}}.
- Three equal vectors at 120 degrees: one minimal three-port group, despite no balanced pair.
- Balanced four-way force set with no balanced proper subset: one four-port group.
- Two positive and two negative collinear unit vectors: two distinct pair partitions, so MULTIPLE.
- Planar wrench test: opposite force and moment ports balance; equal-and-opposite forces with a residual couple are INFEASIBLE.
- Spatial six-component wrench test: validates common-dimension force/moment aggregation.
- Nonzero external force or wrench: appended as an explicit port.

## 5. Algorithm and limits

The implementation enumerates subsets to find inclusion-minimal balanced blocks, then exact-cover partitions. Worst-case complexity is exponential in port count. max_ports and max_partitions are explicit fail-closed limits. A cap hit returns UNRESOLVED, never UNIQUE. Empty port sets, non-finite components, inconsistent dimensions, invalid tolerances, and reserved-label collisions are rejected.

Balance is tested in floating point with a relative tolerance scaled by total port magnitudes. Near-threshold cases need interval or rational certification before stronger claims.

## 6. Claim boundary

This is an equilibrium-only local force/wrench grouping. It omits joint constitutive response, contact, friction, finite-joint stress fields, and joint deformation. Wrench resultants capture force and moment balance but do not identify the internal traction distribution. A balanced block is not necessarily a continuous force trajectory. Local partitions also need compatibility across adjacent joints before global paths can be assembled. No FE convergence, physical experiment, sensor calibration, or code-compliance result is claimed.

A mechanics-complete extension should use a joint port operator or admissible internal joint stress field, include force and moment resultants, and derive transfer correspondence from that operator.
