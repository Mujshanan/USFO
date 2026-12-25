# Finite-Dimensional Path Identifiability Tests

**Research ID:** USFO-PATH-ID-TESTS-001  
**Status:** Exact rational demonstrator and unit tests; not a structural experiment or physical sensor validation.

## 1. Merge–split model

The network has four source-to-sink paths:

\[
p_1=s\!\to a\to c\to d\to t,\quad
p_2=s\!\to a\to c\to e\to t,
\]
\[
p_3=s\!\to b\to c\to d\to t,\quad
p_4=s\!\to b\to c\to e\to t.
\]

Let \(x=(x_1,x_2,x_3,x_4)^T\) be nonnegative path weights. The eight edge-flow observations are \(y=Mx\), with

\[
M=
\begin{bmatrix}
1&1&0&0\\
0&0&1&1\\
1&1&0&0\\
0&0&1&1\\
1&0&1&0\\
0&1&0&1\\
1&0&1&0\\
0&1&0&1
\end{bmatrix}.
\]

The admissible one-parameter family is

\[
x(\lambda)=(\lambda,1-\lambda,1-\lambda,\lambda),
\quad 0\leq\lambda\leq1.
\]

Every edge carries unit flow. Exact rational computation gives

\[
\operatorname{rank}M=3,\qquad
\ker M=\operatorname{span}\{(1,-1,-1,1)^T\}.
\]

The affine admissible-set difference space is the same one-dimensional direction, so the ambiguity dimension is exactly one.

## 2. Restricted measurement library

The edge-flow channels are the rows of \(M\). Any cut resultant formed as a linear combination of these edge channels also factors through \(M\). Its restriction to the ambiguity direction is zero. Therefore:

- all edge observations fail to distinguish \(\lambda\);
- adding any number of cut observations derived only from those edge flows cannot distinguish \(\lambda\);
- the ambiguity persists even with all such cut data.

The algebraic coordinate \(x_1\) has nonzero action on the ambiguity direction and is sufficient to identify \(\lambda\). This is only an algebraic result. The implementation explicitly does not assert that an individual path weight is independently measurable in a physical structure.

The minimum number of unrestricted scalar linear measurements is one. The restricted edge-transfer library has rank zero on the ambiguity space and is insufficient.

## 3. Minimum-cost selection

The code restricts each candidate measurement row to a basis of the ambiguity subspace. It then selects a minimum-weight independent row set by the greedy algorithm for a linear matroid. The guarantee applies only to additive costs and without additional placement, grouping, or compatibility constraints.

## 4. Transformation-induced information loss

A finite source ensemble sample is \((x,y)\in\{0,1\}^2\), with source transfer operator the identity. The target is \(z\in\{0,1\}\), with target transfer operator the identity. Define

\[
H_Q(x,y)=x,\qquad H_T(x,y)=x.
\]

The commuting diagram holds exactly and the target image covers the target sample. Nevertheless, \(H_Q\) is not injective: source states \((0,0)\) and \((0,1)\) collapse to the same target state. Source observational equivalence is not preserved.

A coordinate-swap bijection provides a positive control: exact commuting, coverage, injectivity, and equivalence preservation all hold on the finite sample.

## 5. Implementation

- `examples/path_identifiability.py`: exact rational matrix rank, nullspace, ambiguity-basis, measurement restriction, minimum-cost measurement basis, merge–split model, and finite transformation audit.
- `tests/test_path_identifiability.py`: seven unit tests covering the merge–split kernel, edge/cut non-identifiability, algebraic path-coordinate sufficiency, restricted-library failure, minimum-cost selection, transformation information loss, and bijective preservation.
- `data/path_identifiability_benchmark.json`: machine-readable benchmark and expected outcomes.

Run:

```bash
python -m unittest discover -s tests -p 'test_path_identifiability.py' -v
```

The repository-wide workflow uses unittest discovery. The implementation uses only the Python standard library.

## 6. Claim boundaries

The tests establish exact finite-dimensional algebraic behavior for the declared matrices and finite samples. They do not establish:
- physical realizability of path-coordinate measurements;
- identifiability of continuum current decompositions;
- general transformation theorems beyond the stated finite test;
- FE convergence, sensor calibration, or structural safety;
- novelty or first-of-kind status.

A future physical-observability benchmark must define a sensor or interface observable independently of the path decomposition variable it is intended to identify.
