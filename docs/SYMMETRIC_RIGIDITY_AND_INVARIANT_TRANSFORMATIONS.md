# Symmetric rigidity, equilibrium stress and invariant structural transformations

**Review date:** 24 December 2026  
**Status:** targeted literature synthesis; not a systematic review.

## 1. Why this literature matters to USFO

The four sources supplied for this review address a dimension that is not yet explicit in the USFO realization-space architecture: **symmetry as a constraint on the admissible realization**, not merely as a visual shape descriptor. A symmetric framework is specified by at least a graph action and a compatible geometric group representation. The action may be free or may have fixed vertices with nontrivial stabilizers.

Symmetry can change the relevant rigidity matrix, admissible infinitesimal motions, self-stress spaces, and global uniqueness question. It therefore belongs in a cross-cutting typed model descriptor and context, not as an extra mutually exclusive structural-form family.

## 2. Four source contributions and boundaries

### 2.1 Forced-symmetric global rigidity

Cruickshank, Király, Schulze & Tanigawa (2026), *On Unique Realisations of Graphs under Symmetry Constraints*, arXiv:2611.32559.

The paper studies whether edge lengths and a prescribed finite point-group symmetry determine a framework uniquely up to congruence. It establishes a symmetric extension of a Hendrickson-type necessary condition: for symmetry-generic frameworks with a finite point group acting freely on vertices and at least d+2 vertex orbits, forced-symmetric global rigidity implies forced-symmetric redundant rigidity. It also obtains a genericity result and a combinatorial characterization for the specified symmetric body-bar model.

**USFO implication:** distinguish local/infinitesimal rigidity, finite rigidity, and global uniqueness. Store the prescribed group action and symmetry class as part of the realization problem. Do not apply the free-action theorem to fixed vertices or to arbitrary structural models.

Source: [arXiv:2611.32559](https://arxiv.org/abs/2611.32559).

### 2.2 Non-free symmetry actions

La Porta & Schulze (2024), *Rigidity of Symmetric Frameworks with Non-Free Group Actions on the Vertices*, arXiv:2407.13612. The supplied bibliography additionally reports a 2026 *Discrete & Computational Geometry* publication as “to appear”; this audit independently verifies the arXiv preprint, not the final journal status.

The preprint develops phase-symmetric orbit rigidity matrices for irreducible representations and treats planar reflection and cyclic rotational symmetry when vertices may be fixed by nontrivial group elements. It gives necessary conditions generally within its stated setting and complete combinatorial characterizations for specified planar groups (reflection, half-turn and three-fold rotation).

**USFO implication:** a symmetry descriptor must include vertex stabilizers/orbit types. A quotient graph with only free vertex orbits is not a sufficient representation for non-free actions. Fixed vertices have reduced admissible motion dimensions and change the orbit-rigidity matrix.

Source: [arXiv:2407.13612](https://arxiv.org/abs/2407.13612).

### 2.3 Invariant dual mechanics of tensegrity and origami

Dang & Paulino (2026), *Invariant Dual Mechanics of Tensegrity and Origami*, *PNAS* 123(12), e2519138123. DOI: [10.1073/pnas.2519138123](https://doi.org/10.1073/pnas.2519138123).

The paper establishes a quantitative duality between tensegrity self-stress and infinitesimal mechanisms of a corresponding origami structure. For the paired framework geometry, the equilibrium and compatibility matrices are transposes. It proves that this duality, the relevant self-stress/mechanism dimensions and tensegrity superstability are preserved under nondegenerate linear transformations of the three-dimensional coordinates. It illustrates the construction for closed polyhedral configurations.

**USFO implication:** this is a concrete, theorem-backed family of transformations that preserves selected mechanical invariants. It is a strong benchmark for a typed transformation record: specify the dual pair, nondegenerate linear map, member-force transformation, infinitesimal mechanism mapping, and superstability hypotheses.

**Boundary:** this does not establish preservation of lengths, angles, arbitrary constitutive response, arbitrary external-load response, fabrication constraints or failure behavior. The origami/tensegrity duality has structural and geometric hypotheses; it is not a universal equivalence between arbitrary forms.

Source: [PNAS full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13012028/).

### 2.4 Equilibrium stresses via symmetric averaging

Millar, Schulze & Theran (2026), *Equilibrium Stresses in Frameworks via Symmetric Averaging*, *Journal of Engineering Mathematics* 156, article 1, pp. 1–38. DOI: [10.1007/s10665-025-10496-x](https://doi.org/10.1007/s10665-025-10496-x).

The authors define a symmetric averaging map for a bar-joint framework relative to a subgroup of the graph automorphism group and a compatible orthogonal representation. They study the resulting self-stress spaces, localized/non-localized (extensive) stresses and algorithms for finding non-degenerate symmetric frameworks with many states of self-stress. The work explicitly connects to gridshell design and graphic statics.

**USFO implication:** add symmetry-enforcing generation operators and stress-space diagnostics to the generation and analysis records. Track the input realization, graph action, orthogonal representation, averaging map, output realization and resulting stress basis.

**Boundary:** averaging is a generation operation. It must not be treated as an isometry or as preserving the input edge lengths, displacement response or mechanical equivalence unless those properties are proved for a specific construction.

Source: [Springer full text](https://link.springer.com/article/10.1007/s10665-025-10496-x).

## 3. Proposed USFO representation

For a finite group \(\Gamma\), represent symmetry data explicitly as

\[
\Sigma=(\Gamma,\theta,\tau,\mathcal O,\mathcal H),
\]

where:
- \(\theta:\Gamma\to\operatorname{Aut}(G)\) is the graph action;
- \(\tau:\Gamma\to O(d)\) is the geometric representation;
- \(\mathcal O\) records vertex/edge orbits;
- \(\mathcal H\) records stabilizer subgroups and fixed-point constraints.

A realization is symmetry-compatible when

\[
p(\theta(\gamma)v)=\tau(\gamma)p(v)
\quad \text{for every }\gamma\in\Gamma,\ v\in V(G).
\]

The symmetric realization subset is therefore a constrained subset of the ordinary realization space, indexed by \((\Gamma,\theta,\tau)\). It should not be confused with the quotient by Euclidean congruence. The equivalence group used for uniqueness must be declared separately (including whether congruences must preserve or normalize the prescribed symmetry action).

For non-free actions, orbit representatives alone are insufficient unless stabilizer constraints are retained. Stratify by orbit/stabilizer type where these types change.

## 4. Implications for the USFO axioms and moduli-space programme

1. **Context extension:** add symmetry group, graph action, geometric representation and orbit/stabilizer data to the context or realization constraints.
2. **Stratification:** symmetry type and stabilizer type can index distinct semialgebraic realization subsets; changes in stabilizers or fixed-point incidence may create new strata.
3. **Rigidity outputs:** distinguish full rigidity matrix, symmetry-restricted/orbit matrices, irreducible-representation blocks, self-stress spaces and infinitesimal-motion spaces.
4. **Uniqueness:** distinguish generic local rigidity from global uniqueness under prescribed symmetry and specify the congruence relation.
5. **Transformations:** record symmetric averaging as a generation map, and nondegenerate linear maps as a distinct transformation class with theorem-backed invariant claims for the Dang–Paulino model class.
6. **Verification:** preserve the theorem's hypotheses and map exact invariants. Do not promote an invariant-stress/mechanism result to general response equivalence or code compliance.

## 5. New benchmark opportunities

- **Symmetry-constrained C4:** compare unrestricted C4 placement and fixed-length fibers with reflection/half-turn constraints; explicitly include free and non-free vertex actions and stabilizer changes.
- **Symmetric K4/K5 frameworks:** compare ordinary and symmetry-restricted rigidity ranks and global realization multiplicity.
- **Tensegrity–origami affine family:** implement one published dual pair and verify equilibrium, mechanism dimensions and superstability before/after several nondegenerate linear maps.
- **Gridshell symmetric averaging:** reproduce one published symmetric averaging example, track edge lengths, stress basis, stress support and the actual load-resolving subspace.

## 6. Evidence status

These sources strengthen the literature basis for symmetry-aware realization spaces and selected invariant transformations. They do **not** prove that all structural forms lie in one connected manifold or that arbitrary transformations preserve mechanical meaning. The four papers address distinct model classes and mathematical questions; their results must remain scoped to their respective hypotheses.
