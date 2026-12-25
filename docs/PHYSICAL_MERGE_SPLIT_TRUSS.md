# Physical Merge–Split Truss: Equilibrium and Observability

**Research ID:** USFO-PATH-PHYSOBS-002  
**Status:** Explicit finite-dimensional nonlinear-geometry truss equilibrium; analytic tangent-stiffness check and automated numerical residual tests. Not an experimental validation.

## 1. Geometry and topology

Use nodes

[
s=(-2,0), a=(-1,1), b=(-1,-1), c=(0,0),d=(1,1), e=(1,-1), t=(2,0),
]

and eight axial members

[
(s,a),(s,b),(a,c),(b,c),(c,d),(c,e),(d,t),(e,t).
]

The source-to-sink path family is

[
p_1=s-a-c-d-t,quad p_2=s-a-c-e-t,
]
[
p_3=s-b-c-d-t,quad p_4=s-b-c-e-t.
]

Nodes (s,c,t) are fixed supports. Nodes (a,b,d,e) are free. The four free nodes each connect to two fixed nodes by orthogonal bars.

## 2. Constitutive model and equilibrium

Let the current coordinates be the geometry above. Let stress-free reference coordinates be 0.9 times the current coordinates, so every member has current length (L=sqrt2) and rest length (L_0=0.9sqrt2). Each member is an axial Hookean bar with rigidity (EA=9):

[
N_e=EArac{L_e-L_{0,e}}{L_{0,e}}=1.
]

Thus every member is in unit tension. For an oriented member (i	o j), its unit vector is (n_{ij}=(x_j-x_i)/L). The internal nodal force is the sum of the member axial forces along the member directions.

The balancing external loads at the free nodes are

[
f_a=(0,sqrt2),quad f_b=(0,-sqrt2),quad
f_d=(0,sqrt2),quad f_e=(0,-sqrt2).
]

The support reactions are

[
r_s=(-sqrt2,0),quad r_c=(0,0),quad
r_t=(sqrt2,0).
]

At every node, the sum of internal member forces, applied load, and support reaction (where present) is zero. The implementation computes these residuals from the member geometry and constitutive law rather than inserting zero residuals.

## 3. Local stability

For one axial member, the tangent contribution at the current configuration is

[
K_e=rac{EA}{L_0}nn^T+rac{N}{L}(I-nn^T).
]

At each free node the two incident bars are orthogonal, and their directions form an orthonormal basis. Their summed (2	imes2) tangent block is therefore

[
K_{mathrm{node}}=
left(rac{EA}{L_0}+rac{N}{L}ight)I
=rac{11}{sqrt2}I.
]

There are no free-to-free members, so the free tangent matrix is block diagonal with four such blocks. Its minimum eigenvalue is (11/sqrt2>0). The stated equilibrium is consequently a strict local minimum with respect to the eight free nodal coordinates under the declared fixed supports and load control.

This is a local tangent-stability result for this specific bar model, not a general stability claim for the merge–split graph.

## 4. Path decomposition is not a physical degree of freedom

The fixed member-force magnitude vector is (y=(1,ldots,1)^T). The path weights

[
x(lambda)=(lambda,1-lambda,1-lambda,lambda),
qquad 0leqlambdaleq1,
]

satisfy (Mx(lambda)=y) for every (lambda). In particular, the two endpoint decompositions are distinct:

[
x(0)=(0,1,1,0),qquad x(1)=(1,0,0,1).
]

The truss equilibrium equations, constitutive law, loads, support reactions, coordinates, and tangent stiffness contain no (lambda). The path parameter is introduced only after solving the physical model, to represent alternative decompositions of the same member-force magnitude network.

Therefore every deterministic sensor that reads only the declared physical state—member axial forces, nodal displacements, or support reactions—has the same output for every (lambda). The physical-state fiber does not contain a hidden mechanical mode corresponding to the path pairing.

This establishes intrinsic non-observability **for the declared path-decomposition representation and physical state**. It does not establish that every possible definition of a load path is nonphysical; a different path definition would require its own mechanically derived observable.

## 5. Implementation and tests

- `examples/physical_truss_equilibrium.py`: geometry, axial constitutive response, computed nodal force balance, support reactions, tangent blocks, physical sensor readouts, and path-weight family.
- `tests/test_physical_truss_equilibrium.py`: member-force, residual, tangent-stability, decomposition-invariance, and observability tests.
- Run: `python -m unittest discover -s tests -v`.

The physical solver does not accept (lambda); this is intentional. The path decomposition is audited separately.

## 6. Limitations

- This is a deliberately constructed planar pin-jointed bar system with prescribed supports and balancing nodal loads.
- The model uses a one-dimensional axial constitutive law at a specified finite geometry; it is not a calibrated material model or a detailed continuum stress solution.
- Sensor outputs are ideal deterministic model readouts, not noise-calibrated instruments.
- No FE mesh-convergence study, laboratory experiment, code-compliance assessment, or general continuum observability theorem is claimed.
- The path pairing is a decomposition of scalar member-force magnitudes. It should not be mistaken for a unique physical trajectory of force through a joint.
