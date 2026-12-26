# USFO — Universal Structural Form Ontology

USFO is an extensible, faceted ontology for classifying, representing, generating, analyzing, verifying, and exchanging structural forms.

## Consolidated research core

The normative research model is now [Context-Dependent Structural Realization and Verification](docs/STRUCTURAL_REALIZATION_VERIFICATION.md). It combines context-indexed realization fibers, equilibrium and tangent-stability predicates, and property-specific transformation contracts in one finite-dimensional, model-scoped framework.

The ontology, taxonomy, generation workflow, load-transfer tools, and specialist mathematical notes remain supporting infrastructure. The Context-Transition and Unified Structural-Form documents are historical derivations, not separate core theories. The Cross-Layer document supplies elementary quotient/partial-map lemmas; it is not an independent novelty claim.

The principal exact benchmarks are the parameterized C4 topology family, the rigid-link C4 with a grounded torsional spring, the member-deformable axial-truss C4, and the shallow-arch fold. The next research milestone is a geometrically nonlinear planar frame with axial and bending energy and nonzero-load continuation.


- [Member-deformable C4 equilibrium and tangent certificate](docs/MEMBER_DEFORMABLE_C4.md) — three axial member springs, grounded torsional spring, full four-coordinate Hessian, and exact positive-definiteness bound.
- [Member-deformable C4 implementation](examples/member_deformable_c4.py) and [tests](tests/test_member_deformable_c4.py).


- [Axial-bending shallow-arch fold](docs/SHALLOW_ARCH_BENDING_FOLD.md) — geometrically nonlinear two-bar arch with axial energy, a lumped apex bending spring, nonzero-load continuation, and a rationally enclosed simple fold.
- [Implementation and tests](examples/shallow_arch_bending_fold.py), (tests/test_shallow_arch_bending_fold.py).

## Repository contents

- [Ontology specification](docs/ONTOLOGY.md) — scope, principles, facets, system families, relationships, and open research questions.
- [Literature review](docs/LITERATURE_REVIEW.md) — curated evidence map and source-to-classification decisions.
- [Domain expansion](docs/DOMAIN_EXPANSION.md) — 14 structural domains, classification rules, and coverage gaps.
- [Structured literature registry](data/literature.json) — curated source records with domain and evidence tags.
- [Facet taxonomy](data/taxonomy.json) — 13 orthogonal facets and expanded vocabulary.
- [Normalized class registry](data/classes.json) — 800+ candidate classes with stable, machine-readable identifiers.
- [Design record schema](schema/design.schema.json) — backwards-compatible JSON Schema with an optional six-dimension structural-system model.
- [Practice and research evidence map](docs/GENERATIVE_STRUCTURAL_DESIGN_REVIEW.md) — documented generative-design and topology-optimization workflows, evidence levels, limitations and research opportunities.
- [Practice case registry](data/practice_cases.json) — machine-readable comparative records with source URLs and evidence scope.
- [Context-conditioned generation and verification framework](docs/CONTEXT_CONDITIONED_FRAMEWORK.md) — context model, generation pipeline, verification gates, provenance and certificate-impact rules.
- [CC-SGV framework data](data/context_conditioned_framework.json) — machine-readable stages, context dimensions, verification states, invariants and research hypotheses.
- [Context-conditioned example](examples/context-conditioned-example.json) — illustrative long-span hall exploration; explicitly not an engineering design.
- [Mechanics family audit](docs/MECHANICS_FAMILY_AUDIT.md) — definitions and inclusion/exclusion criteria for seven foundational mechanics families.
- [Mechanics family data](data/mechanics_families.json) — machine-readable definitions and evidence references.
- [Structural-form connectivity graph](docs/STRUCTURAL_FORM_CONNECTIVITY_GRAPH.md) — candidate transformation graph, mechanical-preservation labels, benchmark checks and current evidence limits.
- [Machine-readable connectivity graph](data/structural_form_connectivity_graph.json) — typed nodes and candidate transformation edges.
- [Analytical transition benchmarks](docs/ANALYTICAL_TRANSITION_BENCHMARKS.md) — reproducible closed-form beam/truss and arch/tied-arch comparisons; explicitly not general equivalence validation.
- [Machine-readable analytical benchmark data](data/analytical_transition_benchmarks.json) — declared contexts, results, findings and limitations.
- [Mathematical foundations for the structural moduli space](docs/STRUCTURAL_MODULI_SPACE_FOUNDATIONS.md) — conditional finite-dimensional semialgebraic existence result, regular-locus theorem, Hardt triviality, quotient caveats and continuum-model boundary.
- [Machine-readable structural moduli-space foundations](data/structural_moduli_space_foundations.json) — theorem assumptions, source registry, claim limits and proof obligations.
- [Fixed-length planar C4 linkage stratification](docs/FIXED_LENGTH_C4_LINKAGE_STRATIFICATION.md) — fixed (4,3,3,2) four-bar realization fiber with two regular branches and one singular toggle; restricted Whitney (b) result.
- [Machine-readable fixed-length C4 benchmark](data/fixed_length_c4_linkage_stratification.json), [exact checks and rank utility](examples/fixed_length_c4_linkage.py).
- [C4 placement-domain validator](examples/c4_global_rank_stratification.py) — production validator for the nonzero-cycle-edge domain used by the global C4 benchmark.
- [Certified global planar C4 rank stratification](docs/C4_GLOBAL_RANK_STRATIFICATION.md) — complete two-stratum Whitney (b) decomposition for the unconstrained placement space with nonzero cycle edges; excludes fixed-length fibers.
- [Machine-readable C4 stratification](data/c4_global_rank_stratification.json).
- [Layered finite-dimensional constraint-manifold formulation](docs/LAYERED_CONSTRAINT_MANIFOLD_FORMULATION.md) — balance, equality/inequality constraints, a sufficient full-row-rank regularity test, branch-wise switching analysis and the K4 flattening case.
- [Machine-readable K4 flattening benchmark](data/k4_flattening_constraint_benchmark.json) and [exact constraint regularity assessor](examples/constraint_manifold.py).
- [General finite-framework rigidity-rank stratification](docs/GENERAL_FRAMEWORK_RANK_STRATIFICATION.md) — exact rational K4, C4 and K2 pointwise benchmarks; semialgebraic rank-locus construction; global Whitney-refinement requirements.
- [Machine-readable framework rank benchmarks](data/general_framework_rank_stratification.json) and [exact rational rank utility](examples/general_framework_rank_stratification.py).
- [Unified mathematical architecture for structural-form space](docs/UNIFIED_STRUCTURAL_FORM_SPACE_THEORY.md)
- [Layered structural classification theorem](docs/LAYERED_STRUCTURAL_CLASSIFICATION_THEOREM.md)
- [Cross-layer correspondence and transformation theorem](docs/CROSS_LAYER_CORRESPONDENCE_THEOREM.md) — proves quotient-map descent criteria, partial-transformation compatibility, and conditional context-transition naturality.
- [Mechanically derived, set-valued load-transfer corridors](docs/MECHANICALLY_DERIVED_CORRIDORS.md) — distinguishes mechanical transfer observables, physical corridor candidates and path decompositions; states conservation and symmetry non-identifiability limits, persistence-based stability conditions, transformation obligations and novelty boundaries.
- [Transformation-aware path identifiability and physical observability](docs/PATH_IDENTIFIABILITY_AND_PHYSICAL_OBSERVABILITY.md) — formalizes quotient-class preservation under structural transformations, quantitative identifiability margins, minimum additional linear measurements, physical-observability obstructions, and fail-closed certification.
- [Finite-dimensional path-identifiability tests](docs/PATH_IDENTIFIABILITY_TESTS.md) — exact rational merge–split benchmark, restricted measurement-library failure, minimum-cost algebraic selection, and transformation-induced information loss.
- [Physical-observability obstruction audit](docs/PHYSICAL_OBSERVABILITY_OBSTRUCTION.md) — proves the finite-state sensor impossibility condition for transfer-equivalent decompositions and documents deterministic-sensor consistency tests.
- [Physical merge–split truss benchmark](docs/PHYSICAL_MERGE_SPLIT_TRUSS.md) — explicit eight-member equilibrium model, computed nodal balance and reactions, positive-definite free tangent stiffness, and path-decomposition invariance of physical sensor outputs.
- [Vector-aware joint continuation benchmark](docs/VECTOR_AWARE_JOINT_CONTINUATION.md) — optional exact pairwise force-cancellation semantics, rotation-covariant local matching, and explicit unresolved/multiple outcomes.
- [Constitutive planar pin-joint port operator](docs/JOINT_PORT_OPERATOR.md) — finite-dimensional axial Hookean member law, joint equilibrium and tangent, rotation covariance, and fail-closed local solve; explicitly distinct from global path identifiability.
- [Set-valued joint transfer relation](docs/SET_VALUED_JOINT_TRANSFER_RELATION.md) — inclusion-minimal balanced force/wrench partitions, multi-way joint handling, external force and moment ports, and fail-closed uniqueness classification.
- [Machine-readable cross-layer correspondence model](data/cross_layer_correspondence_theorem.json) — quotient-classification existence relative to a declared universe; conditional o-minimal fiber triviality, many-to-many cross-layer correspondences, and explicit limits on boundaries, mechanical completeness and computability.
- [Machine-readable layered classification model](data/layered_structural_classification_theorem.json).
- [Structural Transition Set Theorem](docs/STRUCTURAL_TRANSITION_SET_THEOREM.md) — model-scoped union of topological, equilibrium, stability, active-set and declared failure transitions, with piecewise-constancy theorem and explicit claim boundaries.\n- [Context-transition theorem](docs/CONTEXT_TRANSITION_THEOREM.md) — states the Thom/Hardt topological-triviality routes, implicit-function equilibrium continuation, tangent-stability persistence, and their distinct claim boundaries.
- [Machine-readable context-transition theorem](data/context_transition_theorem.json) — separates design-description, realization and mechanical solution spaces; formalizes context-indexed stratification, typed partial transformations, scoped mechanical preservation and conditional theorem boundaries.
- [Machine-readable unified structural-form model](data/unified_structural_form_space_theory.json).
- [Stratified structural-form space](docs/STRATIFIED_STRUCTURAL_FORM_SPACE.md) — proposed axioms, context-indexed strata, typed transformations, mechanical-preservation levels and restricted reachability.
- [Machine-readable stratified-space model](data/stratified_structural_form_space.json) — axioms, transformation classes, preservation levels, proof obligations and research hypotheses.
- [Planar triangle configuration-space benchmark](docs/PLANAR_TRIANGLE_CONFIGURATION_SPACE.md) — exact (K_3) realization-space parameterization, disjoint Whitney (b) strata, rigidity-matrix rank drop and finite-versus-infinitesimal rigidity.
- [Machine-readable planar triangle benchmark](data/planar_triangle_configuration_space.json) and [exact-rank implementation](examples/planar_triangle_configuration_space.py).
- [Literature-to-axiom audit](docs/LITERATURE_TO_AXIOM_AUDIT.md) — critical evidence mapping for all twelve proposed axioms, resolved specification defects, remaining proof obligations and recommended repairs.
- [Machine-readable axiom audit](data/literature_to_axiom_audit.json) — per-axiom verdicts, source mappings, limitations, refinements and tests.
- [Formal model](docs/FORMAL_MODEL.md) — mathematical semantics, composition, time-varying systems, and conformance rules.
- [Structural-model examples](examples/structural-model-examples.json) — beam, truss, shell, tensegrity, and adaptive-truss examples.
- [Structural form classification matrix (JSON)](data/form_classification_matrix.json) — provisional, context-scoped multi-facet mappings.
- [Structural form classification matrix (CSV)](data/form_classification_matrix.csv) — spreadsheet export; multi-value IDs use `|` delimiters.
- [Structural form catalogue notes](docs/FORM_CATALOGUE.md) — coverage, classification rules and extension protocol.
- [Taxonomy term/class crosswalk](data/taxonomy_term_class_crosswalk.json) — complete vocabulary mapping register; duplicate labels are disambiguated using taxonomy-parent context while retaining candidate IDs for audit.

- [Structural Transition Set Theorem](docs/STRUCTURAL_TRANSITION_SET_THEOREM.md) — model-scoped union of topological, equilibrium, stability, active-set and declared failure transitions, with piecewise-constancy theorem and explicit claim boundaries.
- [Exact structural transition toy benchmark](docs/STRUCTURAL_TRANSITION_TOY_BENCHMARK.md) — rational semialgebraic fixture showing distinct topology, tangent-stability, active-set and limit-state event locations.

- [Fixed-length C4 context transitions](docs/FIXED_LENGTH_C4_CONTEXT_TRANSITIONS.md) — exact topology transition at b=2, separately tracked rigidity-rank diagnostic, and an independent one-mode stability transition.

- [Exact shallow-arch fold continuation](docs/SHALLOW_ARCH_FOLD_CONTINUATION.md) — two-branch load continuation, simple fold, tangent-stiffness sign change, and rational interval enclosure.


- [Mechanically coupled C4 torsional-spring benchmark](docs/MECHANICALLY_COUPLED_C4.md) — same C4 realization family with a grounded rotational spring; exact branch-scoped equilibrium/stability comparison.
- [Mechanically coupled C4 implementation](examples/mechanically_coupled_c4.py) and [tests](tests/test_mechanically_coupled_c4.py).

## Core principle

Structural form is multi-dimensional. Geometry, topology, structural elements, systems, load-transfer actions, materials, scale, construction, generation methods, analysis, verification, application, and interoperability are represented as distinct but related facets.

The taxonomy is intentionally extensible. No finite list can enumerate every possible geometric form, topology, hybrid system, material, or future construction method.

## Status

Research draft v0.5.0. The literature review is an initial curated review, not an exhaustive systematic review. Class membership is not evidence of structural adequacy or code compliance. Class definitions and source-level evidence still require iterative review.

## Roadmap

1. Expand the literature evidence map by structural domain.
2. Formalize class definitions, inclusion/exclusion criteria, and stable identifiers.
3. Add class-level source citations and provenance.
4. Formalize the six-dimension structural-system model and validate representative instances.
5. Expand class-level definitions, exclusions, and source traceability.
6. Develop loss-aware IFC/CAD/solver mappings.
7. Add generation and verification algorithm contracts.
8. Build representative instances and conformance tests.

## Research review

- [Critical literature review](docs/CRITICAL_LITERATURE_REVIEW.md)
- [Symmetric rigidity and invariant structural transformations](docs/SYMMETRIC_RIGIDITY_AND_INVARIANT_TRANSFORMATIONS.md) — forced-symmetric global rigidity, non-free group actions, tensegrity–origami duality and symmetric averaging.

## Literature evidence audit

- [Full-text clause-level evidence extraction and bibliography identity resolution](docs/FULLTEXT_CLAUSE_EVIDENCE.md)
- [Literature-to-ontology completeness audit](docs/LITERATURE_ONTOLOGY_COMPLETENESS_AUDIT.md) — independent benchmark crosswalk, facet coverage, domain gaps and priority actions.
- [Machine-readable completeness audit](data/literature_ontology_completeness_audit.json) — source-to-form crosswalk and coverage findings.
- [Schanack–Reyes 2026: 83-count reconciliation audit](docs/SCHANACK_REYES_83_COUNT_RECONCILIATION.md) — distinguishes the reported literature count from the taxonomy's 105 form/family/variant records and documents the missing source-attribution evidence.
- [Machine-readable 83-count audit](data/schanack_reyes_2026_83_count_reconciliation.json) — source references, per-node inventory, count semantics and evidence gaps.
- [Independent structural-type candidate inventory](docs/INDEPENDENT_STRUCTURAL_TYPE_INVENTORY.md) — source-triangulated terms from all 15 structural references cited by Schanack & Reyes (2026); includes a prepared, unsent author inquiry and does not claim to reproduce the reported 83.

### Independent candidate adjudication

- [Mechanics-based adjudication of the 55 literature-derived candidate terms](docs/INDEPENDENT_CANDIDATE_ADJUDICATION.md)
- [Machine-readable adjudication registry](data/independent_candidate_adjudication.json)

### Source-by-source reconstruction

- [15-source reconstruction and evidence audit](docs/SOURCE_BY_SOURCE_RECONSTRUCTION.md)
- [Machine-readable source reconstruction audit](data/source_reconstruction_audit.json)
