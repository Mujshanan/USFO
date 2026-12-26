# Constitutive planar pin-joint port operator

## Scope

This benchmark upgrades a local force grouping from equilibrium-only subsets
to a finite-dimensional constitutive port relation. It is deliberately narrow:
an ideal planar pin joins axial Hookean bars whose remote endpoints are fixed.
The joint has two translational degrees of freedom and transmits no couple.
It is not a universal connection law and does not model contact, friction,
joint deformation, finite-joint stress fields, or moment-resisting frames.

## Port law

For member i, with fixed remote endpoint x_i and joint position q,

```
r_i = x_i - q,       l_i = ||r_i||,       n_i = r_i/l_i
N_i = (EA_i/L0_i)(l_i-L0_i)
w_i = N_i n_i
```

Tension is positive; w_i is the force exerted by member i on the joint.
The joint residual is

```
R_c(q) = sum_i w_i(q) + f_c.
```

The tangent stiffness is

```
K_c = sum_i [(EA_i/L0_i)n_i n_i^T
             + (N_i/l_i)(I-n_i n_i^T)].
```

Since D_q R_c = -K_c, Newton updates solve K_c delta = R_c and set
q <- q + delta. A damped line search is used. Singular tangents, invalid
geometry, or nonconvergence return UNRESOLVED rather than a false pass.

The admissible state set for this model is

```
J_c = { (q,w): w_i = N_i(q)n_i(q), R_c(q)=0 }.
```

A single equilibrium solution is not assumed in general. The provided solver
returns one local Newton solution only; it does not enumerate all roots or
certify uniqueness. The result status EQUILIBRIUM means only that the declared
finite-dimensional residual is below the chosen tolerance.

## Benchmark

At the central node c of the existing merge-split truss, four remote endpoints
are a=(-1,1), b=(-1,-1), d=(1,1), e=(1,-1), each with EA=9 and
L0=0.9 sqrt(2). At q=(0,0), each member is in unit tension and the four
outward forces sum to zero. The constitutive model therefore reproduces the
central joint equilibrium independently of the path-pairing parameter lambda.

Changing a rest length or EA changes the port forces, and an asymmetric
constitutive change can destroy equilibrium at the same geometry. The model
therefore distinguishes constitutive admissibility from force balance alone.

## Coordinate covariance

Under a planar rigid rotation Q, transform every remote endpoint, joint
position, and external force by Q. Since lengths are invariant and n_i maps
to Q n_i, each port force maps to Q w_i and the residual norm is invariant.
The regression test checks this covariance numerically.

## Claim boundaries

- The pin transmits force but no couple; a rigid or semi-rigid joint requires
  rotational DOFs and a moment/rotation constitutive law.
- Fixed remote endpoints are a benchmark boundary condition, not a universal
  structural assumption.
- Newton convergence is not a uniqueness or global-existence certificate.
- The local port law does not establish a unique global load path.
- Balanced-block partitions remain a separate decomposition layer.
- No FE convergence, physical experiment, sensor calibration, or code check
  is claimed.
