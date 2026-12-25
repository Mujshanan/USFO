# Vector-Aware Joint Continuation: Merge–Split Truss

**Research ID:** USFO-PATH-VECTOR-003  
**Status:** Finite-dimensional analytical rule with executable regression tests. Optional path semantics, not a universal theory of force transmission through joints.

## 1. Purpose

The scalar path-decomposition model admits
\[
x(\lambda)=(\lambda,1-\lambda,1-\lambda,\lambda),\quad 0\leq\lambda\leq1,
\]
while preserving every member-force magnitude. This does not establish that every pairing is mechanically plausible as a continuous force trajectory. This benchmark tests a stronger local rule using the vector forces exerted by incident members on a joint.

## 2. Joint force convention

At joint c, use the force exerted on c by each tensile member, directed from c toward the other endpoint. With unit axial force and the declared geometry:
\[
v_a=\frac{(-1,1)}{\sqrt2},\quad
v_b=\frac{(-1,-1)}{\sqrt2},\quad
v_d=\frac{(1,1)}{\sqrt2},\quad
v_e=\frac{(1,-1)}{\sqrt2}.
\]
The exact opposite pairs are:
\[
v_a+v_e=0,\qquad v_b+v_d=0.
\]
Thus the unique local exact-cancellation matching is (a,e),(b,d), corresponding to straight-through continuations a-c-e and b-c-d, i.e. global paths p2,p3.

This selects a unique local pairing, not a unique global path: two source-to-sink continuations remain.

## 3. Formal rule

For incident member-force vectors v_i in R^2, a candidate pair is admissible when
\[
\|v_i+v_j\|\leq\tau\max(1,\|v_i\|,\|v_j\|).
\]
An exact-cancellation continuation is a perfect matching of incident members using only admissible pairs.

The implementation returns:
- UNIQUE: exactly one perfect matching;
- MULTIPLE: more than one perfect matching;
- UNRESOLVED: no perfect matching under this rule;
- DEGENERATE: at least one zero-force incident member.

UNRESOLVED is not mechanical failure. It means this pairwise semantics does not determine a continuation. A joint may satisfy total equilibrium
\[
\sum_i v_i+f_c=0
\]
without admitting pairwise cancellation. External joint loads, multi-way transfer, joint-body transfer, and non-axial effects may require a richer relation.

## 4. Covariance

For an orthogonal coordinate transformation R, vectors transform as v_i'=Rv_i. Since
\[
\|Rv_i+Rv_j\|=\|R(v_i+v_j)\|,
\]
the candidate-pair relation and matching set are unchanged. The regression test checks a nontrivial planar rotation.

## 5. Counterexamples to overgeneralization

- Three equal vectors at 120 degrees sum to zero but admit no pairwise perfect matching.
- A balanced four-way force set can likewise have no exact opposite pairs.
- Repeated collinear vectors can admit multiple perfect matchings.

Therefore neither equilibrium nor a unique graph topology guarantees a unique directional continuation. The correct output is unresolved or set-valued whenever the declared matching rule does not identify a unique result.

## 6. Scope and limitations

- The rule is exact pairwise vector cancellation for axial member forces at a pin-jointed node.
- It is not a general constitutive law for joints, not a continuum stress-line definition, and not proof that force physically follows straight geometric trajectories.
- The matching rule omits joint stiffness, contact, shear transfer, distributed stress, finite joint regions, and external joint loads in the pairwise criterion.
- The merge–split result is local. Global path assembly requires compatible pairings at every internal node and explicit treatment of supports, loads, and branching.
- No FE validation, physical experiment, sensor calibration, or code-compliance result is claimed.

## 7. Reproduction

Run: python -m unittest discover -s tests -v

Files: examples/vector_aware_continuation.py and tests/test_vector_aware_continuation.py.
