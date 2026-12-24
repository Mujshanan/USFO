# Literature-to-ontology completeness audit

**Review date:** 24 December 2026  
**Status:** First-pass benchmark audit; research draft  
**Baseline:** `main` at `cbd3cb052f859b5123ac6bbe27b18a4fc5ac6494`

## 1. Executive conclusion

USFO's 13-facet architecture is a defensible general-purpose ontology design, but the current 45-form matrix is **not complete**. It is a representative catalogue with substantial gaps in foundational building systems, shell subtypes, reticulated forms, lifecycle states and context semantics.

A major independent benchmark is Schanack and Reyes (2026), who identify at least 83 structural types and classify them by basal/reticulated form, predominant resistance phenomenon (tension, flexure, compression), dimensional order and evolutionary relationships. Their paper also identifies omissions in earlier classifications, including columns, blocks and Vierendeel beams. USFO must now be crosswalked against their complete source taxonomy rather than assuming its 45 forms cover the field. [Source](https://doi.org/10.3989/ic.7240).

**Do not compare 45 and 83 as coverage percentages.** The units differ: USFO's records are selected archetypes, while the benchmark includes types, subtypes and evolutionary variants. A normalized source-term crosswalk is required first.

## 2. Baseline

| Measure | Main-branch baseline |
|---|---:|
| Facets | 13 |
| Structural form matrix records | 45 |
| Form definition records | 45 |
| Canonical bibliography records | 90 |
| Evidence registry records | 45 |

The 13 facets are GEO, TOP, ELM, SYS, ACT, MAT, SCL, CON, GEN, ANA, VER, USE and INT. They cover substantially more than structural-form naming: they also represent geometry, mechanics, material, generation, analysis, verification and exchange.

## 3. Benchmark literature

### 3.1 Structural-type taxonomy — primary benchmark

Schanack and Reyes (2026), *Clasificación taxonómica de los tipos de estructuras*, **Informes de la Construcción**, 78(583), 7240, pp. 1–12, DOI [10.3989/ic.7240](https://doi.org/10.3989/ic.7240).

The article reports at least 83 structural types and organizes them using:
- basal versus reticulated structures;
- predominant resistance phenomenon: tension, flexure or compression;
- dimensional orders: 1D, 2D and 3D;
- families, types and evolutionary dependencies.

Useful locators:
- Existing classifications and their limitations: §§2.1–2.2, pp. 1–3.
- Basal tension forms: §3.3.2, pp. 4–5.
- Basal flexure forms: §3.3.3, pp. 5–6.
- Basal compression forms: §3.3.4, pp. 6–7.
- Reticulated forms: §3.3.5, pp. 7–8.
- Discussion of the 83 types, mixed resistance and evolutionary dependencies: §4, pp. 8–9.
- Conclusions: §5, pp. 9–10.

This benchmark is especially valuable because it names omissions in earlier schemes and gives explicit evolutionary links. It is not treated as unquestionable ground truth: the authors themselves note that additional types may exist and that predominant resistance must be adjudicated case by case.

### 3.2 Built-environment classification and lifecycle

Royano et al. (2023), *Analysis of classification systems for the built environment: Historical perspective, comprehensive review and discussion*, **Journal of Building Engineering**, 67, 105911, DOI [10.1016/j.jobe.2023.105911](https://doi.org/10.1016/j.jobe.2023.105911).

This review compares CoClass, Uniclass 2015 and OmniClass. It finds no international consensus and identifies gaps in consistent classification and operation/maintenance coverage. This is a lifecycle and information-classification benchmark, not a mechanics taxonomy.

### 3.3 Code semantics and verification

Jędrzejewska et al. (2026), *Eurocode Core Ontology: Building the semantic framework for structural design assistants*, **Advanced Engineering Informatics**, 70, 104218, DOI [10.1016/j.aei.2025.104218](https://doi.org/10.1016/j.aei.2025.104218).

ECO formalizes EN 1990/EN 1991 concepts, actions, partial factors, verification logic and BIM-integrated rule reasoning. It is a useful comparator for USFO's VER and INT facets, but it is scoped to code semantics and a reinforced-concrete slab use case rather than universal form classification.

### 3.4 Multiscale topology and architected materials

Wu, Sigmund and Groen (2021), *Topology optimization of multi-scale structures: a review*, **Structural and Multidisciplinary Optimization**, 63, 1455–1480, DOI [10.1007/s00158-021-02881-8](https://doi.org/10.1007/s00158-021-02881-8).

The review distinguishes homogenization-based, density-based and inverse-homogenization approaches and discusses links between macroscale structural layout and microscale material architecture. This supports stronger formal links across USFO's TOP, MAT and SCL facets.

## 4. Facet-by-facet audit

| Facet | Assessment | Main issue |
|---|---|---|
| GEO | Partial | Need geometric invariants, degeneracies and uncertainty-aware shape descriptors. |
| TOP | Partial | Need topology invariants, identity across representations and scale transitions. |
| ELM | Partial | Need richer connections and physical-versus-idealized element semantics. |
| SYS | Partial | Representative families exist; foundational subtypes and evolutionary branches are missing. |
| ACT | Partial | Separate external actions/load combinations from internal resistance mechanisms. |
| MAT | Partial | Add degradation, variability, interfaces and material-state evolution. |
| SCL | Partial | Formalize homogenization and microstructure-to-global response maps. |
| CON | Partial | Strengthen inspection, maintenance, repair, reuse and end-of-life semantics. |
| GEN | Partial | Formalize grammar operators, admissibility and reproducibility. |
| ANA | Partial | Formalize model-form uncertainty, validation and uncertainty propagation. |
| VER | Partial | Strengthen evidence classes, code mappings and certificate dependency semantics. |
| USE | Partial | Expand form-level coverage of energy, aerospace, protective and geostructural systems. |
| INT | Partial | Add executable mappings, loss metrics and round-trip conformance tests. |

No facet is marked complete. A broad vocabulary is not equivalent to complete formal semantics or validated coverage.

## 5. Structural-form crosswalk: first-pass omissions

The machine-readable audit file records source term, page/section locator, proposed USFO match, match quality and gap. The highest-impact findings include:

| Benchmark type or family | Current USFO position | Audit result |
|---|---|---|
| Straight cable | Catenary cable | Partial; straight cable not distinct |
| Gerber beam | None | Missing candidate |
| Continuous beam | Beam | Partial; continuity not explicit |
| Beam with tie / post-tensioned beam | None | Missing candidate |
| Slab families | None | Missing candidate |
| Portal/moment frame | Beam | Partial; no dedicated frame form |
| Vierendeel beam | Vierendeel truss | Partial; related but not identical |
| Column / pier | Element vocabulary only | Missing candidate as a form |
| Generic wall | Shear-wall core | Partial |
| Block / massive compression body | None | Missing candidate |
| Serpentine wall | None | Missing candidate |
| Tree column | Tree-branching frame | Partial |
| False dome / tied vault | Dome / barrel vault | Partial |
| Pneumatic structures | Air-supported roof | Partial |
| Conical, prismatic, hanging and freeform shells | Some shell forms | Partial |
| Geodesic dome | Space truss / space frame | Partial |
| General lattice | Graded/auxetic/TPMS lattice | Partial |
| Tensegrity families | Tensegrity assembly | Partial; subtype families absent |

A partial match means related coverage, not equivalence. The crosswalk intentionally does not create new canonical form IDs yet.

## 6. Coverage gaps beyond named forms

### 6.1 Structural families
The current matrix is relatively strong in selected bridges, shells, lightweight systems, offshore structures and emerging architected materials. It is weaker in foundational building systems: columns, generic walls, slabs, portal frames, continuous and Gerber beams, post-tensioned systems and hollow beams.

### 6.2 Reticulation and evolution
USFO has topology patterns and related-form links, but it does not yet consistently encode:
- basal-to-reticulated analogues;
- 1D-to-2D-to-3D dimensional transformations;
- derivation by translation, rotation, aggregation or discretization;
- evolutionary/derivation relations separately from `is_a`, `part_of` and analogy.

These should be explicit typed relations, not inferred from labels.

### 6.3 Context and lifecycle
The following should be formalized as linked context modules rather than forced into the structural-form hierarchy:
1. state and configuration history;
2. external actions and environmental exposure;
3. uncertainty and reliability;
4. performance objectives;
5. lifecycle and asset operations;
6. environment and site interaction.

This preserves the 13-facet architecture while making the context model more rigorous.

## 7. Priority work

1. Extract and normalize all 83 benchmark terms, including aliases, hierarchical levels, resistance classes, dimensional orders and evolutionary links.
2. Adjudicate each term against current USFO IDs; record exact, partial, missing or unresolved matches.
3. Add missing foundational archetypes only after deduplication and definition-level review.
4. Add typed relations for derivation, transformation, reticulation, composition and analogy.
5. Formalize state, action, uncertainty, performance, lifecycle and environment modules.
6. Add schema validation, representative examples and conformance tests.
7. Upgrade the literature review to a reproducible systematic review with search logs, screening, deduplication and independent review.

## 8. What this audit does and does not establish

**Established by this audit:** the current 45-form matrix has identifiable omissions relative to a recent peer-reviewed 83-type taxonomy; the 13-facet architecture is broader than that single-axis taxonomy; and the ontology needs stronger evolutionary, lifecycle and context semantics.

**Not established:** that USFO covers a fixed percentage of all structures; that the 83-type benchmark is exhaustive; that the current ontology is universally valid; or that any classified design is safe, code-compliant or certified.

The audit is a first-pass gap analysis, not a systematic review, completeness proof or novelty certificate.

## 9. Sources and machine-readable records

The benchmark bibliography records are in `data/literature.json` under ST-01, CLS-01, ECO-01 and MS-01. The complete first-pass crosswalk, facet assessments, domain gaps, missing context modules and priority actions are in `data/literature_ontology_completeness_audit.json`.
