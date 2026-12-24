# Critical literature review for USFO

**Review date:** 24 December 2026  
**Status:** Expanded narrative/scoping review; not a PRISMA systematic review or exhaustive census.

## 1. Executive assessment

The evidence supports USFO's faceted approach, but not the idea that a single hierarchical tree can classify structural forms adequately. Across disciplines, classification axes vary: structural form and load path; material; span and deck position; element family; geometric morphology; topology/connectivity; kinematic behaviour; scale; use; construction; and analysis method. The same physical system can occupy several categories simultaneously.

The current six-part core model

\[
\mathcal S=(G,T,E,M,B,\mathcal M)
\]

is a useful minimum representation of a structural system, provided it is treated as a *core physical/idealized-system model* rather than a complete lifecycle or design record. The literature indicates that it needs linked, explicit records for (i) state and configuration history, (ii) actions and environmental exposure, (iii) uncertainty/reliability and performance objectives, (iv) lifecycle and inspection/monitoring, and (v) verification/certification evidence. These should remain separate facets or linked modules, not be collapsed into geometry or mechanics.

## 2. Review scope and method

This review re-audited the existing USFO evidence map and searched literature in structural typology, ontology/IFC, form-finding, parametric free-form deformation, optimization, special structures, timber/bamboo, offshore systems, masonry, robustness, lifecycle reliability, and digital twins. Priority was given to review papers, systematic mapping studies, foundational methods, standards/ontology work, and domain classification sources.

This was targeted discovery, not a reproducible systematic search: no database-specific query logs, deduplication protocol, PRISMA flow, independent screening, full-text eligibility assessment, or exhaustive citation snowballing was performed. Several sources were assessed from abstracts, publisher metadata, or accessible excerpts. Consequently, the review identifies well-supported design implications but does not certify every class entry.

## 3. Cross-literature findings

### 3.1 No single-axis taxonomy is sufficient

Bridge classification explicitly varies with purpose: materials, span, movable-bridge position, span type, deck location, use, geometric shape and structural form. Structural-form families (beam, rigid-frame, truss, arch, cable-stayed, suspension) are especially useful because they correspond to different load paths. Tall-building classifications similarly emphasize the mechanism of lateral-load resistance and evolve as new systems appear.

**USFO decision:** retain orthogonal facets and multi-label membership. Distinguish application context from structural system: “bridge” or “offshore platform” is a use/context class, while “arch”, “truss”, “jacket”, or “tension-leg platform” describe structural-system families.

### 3.2 Geometry, topology, and structural action must not be conflated

The gridshell mapping literature distinguishes a shell made from a surface from a gridshell whose structural system is a grid of linear members. It also notes inconsistent use of terms such as gridshell, lattice shell and reticulated shell. Shells typically combine membrane and bending actions; gridshell behaviour depends on member layout, joints, bracing, and erection/bending history.

**USFO decision:** preserve separate geometry, topology, element, and action facets. Add explicit preferred labels, synonyms, definitions, and disambiguation notes. For each class, specify whether it denotes physical construction, geometric shape, connectivity pattern, or analytical idealization.

### 3.3 Structural system families require compositional descriptions

Special-structure literature covers space frames, cable-strut and tensegrity systems, air-supported structures, deployables, cable nets, membranes, geodesic domes, folded plates and thin shells. Timber literature explicitly distinguishes all-timber from hybrid timber systems. Reciprocal frames add mutual support, modularity, adaptability and redundancy.

**USFO decision:** classes should be composable. Use component-level records and typed relations rather than forcing a hybrid into one exclusive leaf. Examples include cable-net + membrane + compression ring + anchors, or timber frame + concrete core + composite floor.

### 3.4 Kinematics and prestress are defining attributes for special systems

Deployable structures are defined by multiple predetermined configurations and controlled transformation. Scissor structures, origami, deployable trusses, masts and membranes therefore need state and mechanism data. Tensegrity is distinguished by prestressed, self-stable pin-connected systems with compression struts and tension tendons.

**USFO decision:** model kinematic constraints, degrees of freedom, actuation, configuration, prestress and equilibrium state as explicit attributes. A single static geometry is insufficient for a deployable or adaptive structure.

### 3.5 Generation methods are not structural classes

Form-finding methods for networks include force density, dynamic relaxation and updated reference strategies. Membrane design literature treats form-finding as an initial equilibrium problem. Topology optimization reviews classify methods such as density-based/SIMP, hard-kill/ESO, level-set and phase-field; multiscale optimization links structural layout to microstructure. Generative design reviews describe a progression from automation to deep generative models integrated with optimization.

**USFO decision:** place form-finding, FFD, graph grammars, topology optimization, evolutionary search and AI generation under GEN. Record the resulting structure independently under SYS/GEO/TOP/ELM/ACT. Store method parameters, constraints, software/version and provenance as generation records.

### 3.6 FFD is a parameterization/deformation method, not a structural form

Free-form deformation can provide a shape parameterization independent of the analysis mesh and underlying PDE model; control-lattice methods can themselves be topology-adjustable. These are computational representation and design-space concepts.

**USFO decision:** represent FFD in a parameterization/generation module. Record the control lattice, deformation domain, parameter vector, mapping, constraints and resulting geometry revision. Do not classify an FFD control lattice as the physical structure's topology unless it actually corresponds to physical connectivity.

### 3.7 Ontology and interoperability research supports modular semantics

A review of 142 AEC ontology papers (2000–2021) identifies diverse application domains and continuing integration limitations. IFC–ontology reviews emphasize semantic mapping and lifecycle interoperability. IFC Structural Analysis Domain provides useful analysis-model concepts, but should not be mistaken for a universal ontology of all physical systems, materials, solver discretizations and evidence.

**USFO decision:** maintain canonical USFO identifiers and publish explicit mappings to IFC, BOT, QUDT, SKOS and relevant domain ontologies where justified. Each mapping must state equivalence, narrower/broader relation, transformation, and information loss. Do not claim a one-to-one mapping where semantics differ.

### 3.8 Verification, reliability and lifecycle are not optional metadata

Recent semantic-web work integrates FEA with automated compliance checking. The 2026 Eurocode Core Ontology formalizes actions, partial factors and verification logic in a modular semantic framework. Reliability and lifecycle reviews cover uncertainty, risk, deterioration, maintenance, inspection, monitoring, Bayesian updating, robustness and resilience. Digital-twin research emphasizes static and dynamic information across design, fabrication, construction and operation.

**USFO decision:** add linked VER and lifecycle/reliability modules. A class label or analysis result is not a certificate. Verification records must bind to an exact model revision, assumptions, load combinations, code edition, material data, solver, evidence, reviewer and validity/invalidation conditions.

## 4. Critical review of the six-dimensional core

| Dimension | Literature support | Gaps / required refinement |
|---|---|---|
| Geometry G | Strong | Distinguish physical geometry, idealized geometry, parametric design geometry and numerical geometry; include uncertainty/tolerance |
| Topology T | Strong | Support graph, hypergraph, cell complex and continuum domain; physical topology must be distinct from FE mesh topology |
| Elements E | Strong | Separate physical components, interfaces, joints, supports and idealized analysis elements; include hierarchical assembly |
| Materials M | Strong | Include constitutive law, anisotropy, degradation, rate/temperature effects, material uncertainty and spatial grading |
| Boundary/loading B | Strong but overloaded | Separate actions/load cases, supports/constraints, contact, prestress, initial conditions and environmental fields; retain combinations and temporal histories |
| Mechanics Mcal | Strong but broad | Separate kinematics, equilibrium, constitutive response, stability, dynamics, failure, robustness and performance measures |

**Conclusion:** retain the six dimensions as the minimum core; do not describe them as mathematically complete or universally sufficient. Define them as a typed representation of a chosen physical system or idealization at a stated scale, configuration and time.

## 5. Domain coverage audit

| Domain | Current evidence | Assessment |
|---|---|---|
| Bridges | Book-level classification and cable/progressive-collapse studies | Good initial family coverage; needs movable, integral, extradosed, stress-ribbon and footbridge distinctions |
| Tall buildings | Classification and review literature | Good; needs explicit lateral-load mechanism, height range only as context, and hybrid/composite systems |
| Shells/gridshells | Systematic mapping and form-finding references | Good; terminology needs controlled vocabulary and physical/idealized distinctions |
| Tension/membrane/pneumatic | Review-level design and form-finding evidence | Moderate; add cable-net, air-supported vs air-inflated, edge/anchor systems and environmental coupling |
| Deployables/adaptive | Classification review and scissor review | Good start; add state graph, kinematic constraints, actuation and locking |
| Tensegrity | Dedicated review | Good; encode prestress feasibility and self-equilibrium separately from visual resemblance |
| Masonry/historic | Arch/vault and cross-vault reviews | Moderate; add discontinuum/joint/contact assumptions, damage, repair and heritage constraints |
| Timber/reciprocal | Timber system review and 2025 reciprocal-frame paper | Moderate; bamboo and connection typologies remain under-supported |
| Bamboo | Material/design and standards reviews | Underdeveloped; distinguish natural culm, engineered bamboo products, joints, durability and design-code status |
| Offshore/marine | Fixed/floating platform review | Moderate; add floating wind, mooring, risers, hydrodynamic coupling and marine degradation |
| Underground/geotechnical | Tunnel taxonomy and support classifications | Underdeveloped; distinguish ground-structure composite system, excavation sequence, primary/secondary lining and temporary support |
| Architected materials | Multiscale topology-optimization reviews | Moderate; distinguish unit-cell topology, effective constitutive behaviour and macroscale load-bearing topology |
| Bio-inspired | Selected reviews | Underdeveloped; label biological analogy separately from demonstrated mechanical equivalence |
| Robustness/reliability/lifecycle | Recent reviews | Major gap in current class metadata and model records |
| Ontology/interoperability | AEC ontology and IFC integration reviews | Strong motivation; needs formal mapping tests and semantic validation |

## 6. Required ontology corrections

1. **Add class-level definition records.** Every class should have definition, inclusion criteria, exclusions, synonyms, parent, facet, evidence references, evidence status, confidence, and revision history.
2. **Introduce typed relations.** At minimum: `is_a`, `part_of`, `composed_of`, `supports`, `connected_to`, `prestresses`, `transforms_into`, `generated_by`, `analyzed_by`, `verified_against`, `mapped_to`.
3. **Add explicit state/configuration records.** Necessary for deployable, adaptive, damaged, staged and floating systems.
4. **Separate actions from constraints.** A load is not a support; an environmental field is not a material property. Record load cases, combinations, time histories and uncertainty.
5. **Add reliability/performance assurance.** Reliability, risk, robustness, redundancy, resilience, serviceability, durability and sustainability are related but not synonyms.
6. **Separate representation layers.** Physical/as-built, design-intent, analytical idealization, FE mesh and digital twin must be linked but not substituted for one another.
7. **Add provenance and evidence lineage.** A certificate should refer to immutable model revision and evidence graph, not merely to a class or project name.
8. **Define scale and system boundary.** Every classification assertion should state the scale and boundary of the object being classified.

## 7. Terminology issues to resolve

- **Topology:** distinguish physical connectivity from geometric mesh connectivity and optimization material layout.
- **Shell / gridshell / reticulated shell:** use explicit definitions; avoid treating these as interchangeable synonyms.
- **Tensegrity:** require structural criteria (prestress, tension-only tendons, compression struts and self-equilibrium), not just cable-strut appearance.
- **Deployable / adaptive / morphing:** distinguish discrete reconfiguration, continuous shape change, and feedback-controlled adaptation.
- **Hybrid:** identify which systems/materials/actions are combined and how they transfer forces.
- **Form-finding / optimization / generative design:** distinguish equilibrium search, objective-driven optimization and broader design-space generation.
- **Resilience / robustness / redundancy:** maintain separate definitions and measurable indicators.

## 8. Research gaps and priorities

**Priority A — ontology correctness:** controlled definitions, synonyms, disjointness constraints, class relations, provenance and schema-level semantic checks.

**Priority B — mechanics and certification:** state-dependent mechanics, load/action representation, uncertainty, reliability, robustness, code checks and certificate continuity.

**Priority C — underrepresented domains:** bamboo, geotechnical systems, dams/retaining structures, marine renewables, movable bridges, temporary works, seismic isolation/damping, fire/blast, connections and foundations.

**Priority D — computational generation:** FFD and parametric control, topology grammars, multiobjective and robust optimization, AI-generated candidates, independent verification and reproducibility.

## 9. Recommended next work

- Build a claim-to-source matrix; one reference should support a specific definition or distinction, not an entire broad branch.
- Screen the bibliography and source full texts; record search databases, search strings, inclusion/exclusion criteria, date range and duplicate removal.
- Review each of the 808 candidate classes for duplicate labels, synonym collisions, parent errors, facet confusion and unsupported specificity.
- Select a representative benchmark set across system families; test whether one schema can describe each without forcing inappropriate fields.
- Add semantic validation beyond JSON Schema: identifier resolution, typed relation constraints, valid class/facet membership, state transitions and provenance closure.
- Publish mappings and conformance tests separately from the core ontology.

## 10. Selected literature

The expanded machine-readable source register is in `data/literature.json`. Key sources include:

- Günel & Ilgın (2007), classification of tall-building structural systems, *Building and Environment*. https://doi.org/10.1016/j.buildenv.2006.07.007
- Lin & Yoda (2017), *Bridge Engineering: Classifications, Design Loading, and Analysis Methods*. https://www.sciencedirect.com/book/monograph/9780128044322/bridge-engineering
- Dyvik, Manum & Rønnquist (2021), gridshell systematic mapping study. https://doi.org/10.3390/app112411731
- Fenci & Currie (2017), deployable structures classification review. https://doi.org/10.1177/0266351117711290
- Gómez-Jáuregui et al. (2023), tensegrity review. https://doi.org/10.3390/app13158669
- Veenendaal & Block (2012), structural form-finding methods. https://doi.org/10.1016/j.ijsolstr.2012.08.008
- Wu, Sigmund & Groen (2021), multiscale topology optimization review. https://doi.org/10.1007/s00158-021-02881-8
- Farghaly, Soman & Zhou (2023), AEC ontology review. https://doi.org/10.1016/j.jii.2023.100519
- Jia, Ma & Zhang (2024), IFC and ontology integration review. https://doi.org/10.3390/buildings14040911
- Premrov & Žegarac Leskovar (2023), timber structural systems review. https://doi.org/10.3390/buildings13071820
- Amaechi et al. (2022), fixed and floating offshore structures review. https://doi.org/10.3390/jmse10081074
- Patlakas et al. (2024), semantic-web compliance checking with FEA. https://doi.org/10.1016/j.aei.2024.102448
- Jędrzejewska et al. (2026), Eurocode Core Ontology. https://doi.org/10.1016/j.aei.2025.104218
- Kim & Frangopol (2026), probabilistic lifecycle optimization review. https://doi.org/10.1016/j.probengmech.2026.104060

## Limitations

This review is a critical scoping synthesis, not a complete systematic review. It does not establish novelty, validate the full taxonomy, or provide design advice. Class-level claims require further full-text appraisal and expert review.


## Additional 2026 literature: symmetric rigidity and invariant transformations

Four additional sources sharpen the mathematical treatment of structural realization spaces:

- Cruickshank, Király, Schulze & Tanigawa (2026), [*On Unique Realisations of Graphs under Symmetry Constraints*](https://arxiv.org/abs/2611.32559), studies forced-symmetric global rigidity and redundant rigidity under finite point-group actions. Its main necessary-condition result assumes a free vertex action and at least d+2 vertex orbits; its body-bar characterization is model-specific.
- La Porta & Schulze (2024), [*Rigidity of Symmetric Frameworks with Non-Free Group Actions on the Vertices*](https://arxiv.org/abs/2407.13612), develops phase-symmetric orbit rigidity matrices for planar reflection/rotational actions with fixed vertices. The final journal status supplied as “to appear” was not independently verified here; the arXiv full text is the verified record.
- Dang & Paulino (2026), [*Invariant Dual Mechanics of Tensegrity and Origami*](https://doi.org/10.1073/pnas.2519138123), proves selected self-stress/infinitesimal-mechanism duality and superstability invariance under nondegenerate linear transformations for its corresponding tensegrity/origami framework class.
- Millar, Schulze & Theran (2026), [*Equilibrium Stresses in Frameworks via Symmetric Averaging*](https://doi.org/10.1007/s10665-025-10496-x), develops symmetry-enforcing averaging and studies resulting equilibrium stress spaces, including applications to gridshell design.

**USFO implication:** represent symmetry through a finite group, graph action, orthogonal representation, vertex/edge orbits and stabilizers. Keep local rigidity, global uniqueness, self-stress dimension, infinitesimal mechanisms and mechanical response as separate outputs. Symmetric averaging is a generation map, not an assumed equivalence; nondegenerate linear invariance is theorem-backed only for the stated tensegrity/origami model class. See [the dedicated symmetry and invariant-transformation review](SYMMETRIC_RIGIDITY_AND_INVARIANT_TRANSFORMATIONS.md).
