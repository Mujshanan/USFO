# Set-Valued Joint Transfer Relation

**Research ID:** USFO-JTR-001  
**Status:** Finite-dimensional equilibrium decomposition with explicit algorithmic limits. Not a constitutive model of a joint and not, by itself, proof of a physical load path.

## 1. Definition

Let the force exerted on a joint by incident port i be v_i in R^2. A nonzero external joint force f_c is represented as an additional port. The equilibrium check is
\[
\sum_i v_i+f_c=0.
\]
A subset B of ports is balanced when
\[
\sum_{i\in B}v_i=0.
\]
It is inclusion-minimal if no nonempty proper subset is balanced. A joint decomposition is a partition of all ports into inclusion-minimal balanced blocks:
\[
\mathfrak J_c(v,f_c)=\{\mathcal P: \mathcal P\text{ partitions all ports into inclusion-minimal balanced blocks}\}.
\]
The result is a set of force groups, not a unique physical trajectory. A balanced block may be multi-way.

## 2. Existence of a minimal-block partition

**Proposition (finite balanced partition).** If the finite set of declared force ports has zero total resultant, then at least one partition into inclusion-minimal balanced blocks exists.

*Proof.* If the full port set is inclusion-minimal balanced, it is already such a partition. Otherwise it contains a nonempty proper balanced subset B. Its complement is also balanced because the total resultant and the resultant of B are both zero. Apply the same argument recursively to B and its complement. Since each split strictly reduces finite set cardinality, the process terminates in inclusion-minimal balanced blocks. The proposition establishes existence, not uniqueness.

This proposition is exact over the stated vectors. The implementation uses floating-point tolerance, so numerical near-balance can alter the combinatorial result; the implementation therefore reports its tolerance and resource limits rather than treating its output as an exact certificate.

## 3. Status semantics

- UNIQUE: exactly one minimal-balanced-block partition.
- MULTIPLE: more than one partition.
- UNRESOLVED: zero-force port, resource cap, or no complete partition under the declared algorithm.
- INFEASIBLE: total declared resultant does not satisfy joint equilibrium within tolerance.

UNIQUE means unique under this equilibrium-only grouping rule. It does not mean unique constitutive, continuum, or experimentally observable load path.

## 4. Benchmarks

- Central merge–split truss: unique partition {{a,e},{b,d}}.
- Three equal vectors at 120 degrees: one minimal three-port block, despite no balanced pair.
- Balanced four-way joint with no balanced proper subset: one four-port block.
- Two positive and two negative collinear unit vectors: two distinct pair partitions, so MULTIPLE.
- Nonzero external joint force: appended as an explicit force port.
- Nonzero total resultant: INFEASIBLE.

## 5. Algorithm and limits

The implementation enumerates subsets to find inclusion-minimal balanced blocks, then exact-cover partitions. Worst-case complexity is exponential in port count. max_ports and max_partitions are explicit fail-closed limits. A cap hit returns UNRESOLVED, never UNIQUE. Empty port sets, non-finite components, invalid tolerances, and reserved-label collisions are rejected as invalid input.

Balance is tested in floating point with a relative tolerance scaled by total port magnitudes. Near-threshold cases need interval or rational certification before stronger claims.

## 6. Claim boundary

This is an equilibrium-only local force grouping. It omits moment transfer, joint constitutive response, contact, friction, finite-joint stress fields, and joint deformation. It does not prove that each block corresponds to a continuous force trajectory. Local partitions also need compatibility across adjacent joints before global paths can be assembled. No FE convergence, physical experiment, sensor calibration, or code-compliance result is claimed.

A mechanics-complete extension should use a joint port operator or admissible internal joint stress field, include force and moment resultants, and derive transfer correspondence from that operator.
