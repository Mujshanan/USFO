# Full-text clause evidence and bibliography identity resolution

**Status:** partial full-text extraction; research draft. This is not a completed 45-form systematic review.

## 1. Clause-level evidence protocol

A definition is decomposed into atomic claims. Each reviewed claim carries a source ID, locator, evidence access level, disposition and scope note. A page/section locator is required; abstract and table-of-contents evidence are explicitly distinguished from full-text evidence.

- `supported`: the inspected passage directly supports the stated clause.
- `qualified`: the passage supports only part of the clause or requires a USFO synthesis step.
- `not_established`: the source does not establish the clause; further evidence is required.
- Clauses with no extraction remain unreviewed. No inference is made from missing evidence.

## 2. Full-text extractions completed in this batch

### Gridshell and bending-active gridshell — SH-01

Dyvik, Manum and Rønnquist, *Gridshells in Recent Research—A Systematic Mapping Study* (2021):

- §1.1, journal p. 3: defines gridshell/lattice shell/reticulated shell as a shell formed by a grid of linear members rather than a continuous surface.
- §1.1, journal p. 3: defines bending-active gridshells as members initially flat and bent into shape; after bending, connections and added bracing/cables restrain movement and provide in-plane shear stiffness.
- §1.1, journal p. 3: defines topology as the connectivity logic between members and nodes, corresponding to edges and vertices in a mesh.
- §4.1: explicitly notes limits of the mapping and that full papers were not included in its own screening/classification. USFO therefore uses its direct definitions carefully and does not treat the review as proof of every mechanical clause.

### Scissor-linkage deployable and morphing frame — DP-01

Fenci and Currie, *Deployable Structures Classification: A Review* (2017):

- Literature Review, p. 2: distinguishes deployable kinematic mechanisms from demountable kit-of-parts systems; deployment proceeds from compact to open configuration and reaches a stable load-bearing state.
- Literature Review, pp. 3–4: summarizes Merchan's strut/surface classification and scissor-hinged mechanisms.
- Discussion of hybrid structures, pp. 7–8: proposes interpreting hybrid deployables as combinations of rigid links and deformable/flexible components, a kinematics-based rather than morphology-based distinction.
- Stevenson classification, pp. 10–12, Figure 11: lists retract/deploy/fold/deform transformations and identifies straight, curved, angulated and cable-scissor structures.
- Figure 10, p. 11: shows undeployed, intermediate and deployed configurations of a tensegrity system.

The review supports state-aware classification and transformation categories. It does not prescribe the complete USFO verification checklist for fatigue, actuation, locks or stability at every state; those remain engineering requirements to be supported separately.

### Auxetic and multiscale lattice forms — MM-01

Wu, Sigmund and Groen, *Topology Optimization of Multi-scale Structures: A Review* (2021):

- §2.1, journal pp. 1456–1457: places multiscale optimization in the context of homogenization-based structural optimization.
- §2.3, journal pp. 1458–1459: defines inverse homogenization as using periodic unit-cell homogenization to design microstructures with desired effective properties; specifically mentions negative-Poisson-ratio microstructures.
- §5 and Table 1, journal pp. 1468 onward: distinguishes categories of multiscale topology optimization by unit-cell freedom and density parameterization.

This directly supports auxetic unit-cell design and multiscale unit-cell modelling. It does not specifically validate TPMS geometry or manufacturing-defect clauses.

### Offshore platform forms — OF-01

Amaechi et al., *Review on Fixed and Floating Offshore Structures. Part I* (2022):

- §2.2: distinguishes conventional fixed platforms, compliant towers, junction platforms and bridged platforms.
- §3.4: distinguishes fixed-bottom and floating offshore wind turbine support concepts and describes seabed mooring for floating wind systems.
- §3.5: describes semi-submersible pontoons and columns and their operating principle.
- §3.8: identifies jacket platforms as steel-based fixed platforms.
- §3.10: describes TLP tendons anchored from seabed to floating platform and kept under continual tension.

The source is a review and contains broad platform taxonomy. It does not replace project-specific design standards or primary structural mechanics studies.

## 3. Abstract-only and TOC-only evidence

- **RF-02, reciprocal frames:** publisher abstract, pp. 80–86, supports short bars spanning a larger surface and the importance of inter-member force interaction. Full-text passage extraction remains pending.
- **BR-06, extradosed bridges:** publisher abstract, pp. 231–239, supports the intermediate position between girder and cable-stayed forms and explicitly reports an indistinct extradosed/cable-stayed boundary. Full text remains inaccessible in this pass.
- **SH-04, shell textbook:** publisher table of contents provides chapter page ranges for cylindrical shells (39–83), circular domes (85–163), conoidal/elliptical/conical domes and hyperbolic shells (165–214), and circular barrel vaults (215–291). These are chapter locators only, not full-text clause evidence.

## 4. Bibliography duplicate resolution

Ten historical IDs in nine DOI/URL groups were marked as deprecated aliases and linked to canonical IDs. Historical records remain in the bibliography to preserve stable IDs and citation compatibility; new links should use canonical IDs.

| Canonical ID | Historical alias IDs | Identity resolution |
|---|---|---|
| BR-01 | BR-04, BR-05 | Same Lin & Yoda book; chapter-specific citation scopes retained in alias notes. |
| SH-01 | SH-03 | Same Dyvik et al. article and DOI. |
| DP-01 | DP-04 | Same Fenci & Currie article and DOI. |
| OF-01 | OFF-03 | Same Amaechi et al. article and DOI. |
| MM-01 | TO-02 | Same Wu, Sigmund & Groen review and DOI. |
| MM-02 | OPT-02 | Same Osanov & Guest review and DOI. |
| ONT-01 | ONT-05 | Same Farghaly et al. article and DOI. |
| ONT-04 | ONT-07 | Same Jędrzejewska et al. article and DOI. |
| ROB-01 | ROB-03 | Same robustness/redundancy article and DOI. |

All USFO form-definition and evidence-audit links have been canonicalized. Alias records remain resolvable through `canonical_id`; no historical ID was deleted or renumbered.

## 5. Remaining work

The remaining 45-form review still needs clause-level passages for beam/truss/arch/cable systems, bridge subtypes, high-rise systems, shell subtypes, membranes, timber, underground systems, bio-inspired systems, morphing frames and architected materials. Some current clauses are USFO design rules rather than literature definitions; these need to be marked as synthesis or moved to classification/verification guidance instead of being presented as sourced definitions.

No class should be promoted to universal or normative status solely because a review article uses a similar label.


## 6. Additional clause-level extractions (second batch)

### Beams and skeletal trusses

- **Beam — MECH-07:** Udoeyo, *Structural Analysis*, §1.4 and §§4.1–4.2. The open textbook describes transverse loading and identifies normal/axial force, shear force and bending moment as internal actions. This directly supports the beam section-resultant clause.
- **Pratt and Warren trusses — TR-01:** Megson, *Structural and Stress Analysis*, Chapter 4 overview and §4.1, Figure 4.1. The excerpt identifies Pratt, Warren and other plane-truss configurations and discusses their bridge/roof uses. It is direct typology evidence, but does not by itself establish every connection assumption in a real structure.
- **Space truss — TR-01:** Chapter 4 overview explicitly covers analysis of both plane and space trusses. This supports the 3D truss category; stability and boundary assumptions still require project-level analysis.

### Bridge systems — BR-07

White, *Steel Bridge Design Handbook*, Chapter 4, AISC/NSBA (2022), is accessible as a full-text handbook:

- §2.3, printed pp. 16–17: box girders use closed sections, develop circumferential St. Venant shear flow, and exhibit distortion/plate-bending and warping effects.
- §2.4, printed pp. 21–22: truss bridges derive efficiency from triangulation and axial tension/compression; roadway position relative to the truss depth distinguishes deck, half-through and through arrangements.
- §2.5, printed pp. 23–24: arch ribs primarily resist compression; horizontal thrust is carried by foundations or a tie; the relative stiffness of arch rib and tie affects live-load sharing.
- §2.6, printed pp. 27–34: suspension and cable-stayed bridges are distinguished by how the deck is supported. Suspension bridges use main cables and suspenders, with towers and anchorages; cable-stayed bridges support the deck directly from towers with relatively straight stays.

### Masonry arches and vaults — MA-04

Nilsson, *Theory of Masonry Vaults* (Chalmers, 2014):

- §General Behavior of Masonry Vaults, printed p. 24: unreinforced masonry vault stability depends on balancing forces in compression; the thrust line must remain within the vault thickness to avoid tension.
- §Horizontal Thrust and Boundary Conditions, printed p. 27: support movement/deflection is identified as a cause of failure or crack propagation; the chapter discusses buttressing and ties as thrust-containment measures.

### Tall-building structural systems — TB-04

Ali and Al-Kodmany, *Structural Systems for Tall Buildings* (2022):

- §3.3, Shear Wall Systems: shear walls and cores resist lateral wind/seismic actions, may carry gravity loads, and act as flexural vertical cantilevers.
- §§3.4–3.5: rigid floor diaphragms couple shear walls and frames; relative stiffness affects lateral-load sharing; outriggers couple the core and perimeter structure.
- §3.6.4: tube-in-tube systems combine a stiff inner core and closely spaced outer perimeter columns.
- §3.7.2: diagrids are modified braced tubes with exterior diagonal members crossing at nodes; the lattice-like perimeter behaves shell-like and contributes in-plane stiffness.

### Segmental tunnel lining — TUN-02

Neu et al., *Tunnel Linings* (2023), §5.1, chapter pp. 253–327:

- Segmental linings are load-bearing rings composed of multiple concrete segments joined at longitudinal and ring joints.
- The chapter identifies soil-structure interaction as crucial and describes its activation during annular-gap grouting in the construction state.

These extractions add clause support for 15 further forms. They do not close all remaining clauses: Vierendeel behaviour, flying buttresses, diaphragm-wall excavations, and several material/biological archetypes still need dedicated primary sources.


## 7. Additional clause-level extractions (third batch)

### Tensegrity — TEN-01

Gomez-Jauregui et al. (2023), *Tensegrity Applications to Architecture, Engineering and Robotics: A Review*:

- Abstract and §1, lines 176–194: tensegrity is defined as a prestressed, self-stable, pin-connected framework of compression struts and tension tendons. The review warns that generic bar-tendon assemblies are not necessarily in equilibrium and that global stability must be checked.
- §1, lines 197–208: identifies self-equilibrium and deployability and discusses form-finding and analysis methods.

### Cable and membrane systems — CAB-01 and MEM-01

- **Catenary cable — CAB-01:** Costa et al. (2022), publisher abstract and article section map, support catenary equilibrium, initial prestressing and geometric/material nonlinearities. This remains abstract-level evidence pending full equation and figure extraction.
- **Prestressed membrane roof — MEM-01:** Kneen (1990), publisher abstract, pp. 135–149, states that architectural membranes are prestressed to maintain tension and reduce deflections; it distinguishes air-supported and tension-type systems.
- **Air-supported roof — MEM-01:** the same abstract supports the category distinction, but detailed pressure-loss stability and emergency-state clauses are not established by the abstract.

### Folded plates — FP-01

Samuelsson and Vestlund (2015), *Structural Folding*, Chalmers thesis:

- §3.2, pp. 19–20: folded plates are thin planar structural surfaces; folds form lines of stiffness.
- §§3.2.1 and 3.2.3, pp. 19–21: beam and plate action depend on structural depth; longitudinal plate strips and transverse slab bending jointly transfer loads.
- §§3.2.5–3.2.6, pp. 20–22: lateral buckling, edge restraint, post-tensioning and hinge/mechanism formation affect stability. Large openings can change behaviour toward a Vierendeel frame, showing a useful classification boundary.

### Glulam arches — GLU-01

Swedish Wood, *The Glulam Handbook*, Volume 2 (2024), Chapter 11:

- §11.2, p. 155: arch geometry should follow the thrust line of the governing load combination to reduce bending.
- §11.3, pp. 155–158: three-hinged arches are analysed through normal force, shear, horizontal thrust, bending moment and support reactions.
- §11.4, pp. 159–164: stability control includes in-plane and out-of-plane buckling; §11.5 addresses tension perpendicular to grain and shear.

### Flying buttresses — FLY-01

Macdonald, *Structure and Architecture*, 3rd ed., Chapter 7, pp. 122–123, Figures 7.2–7.3:

- The flying buttress transmits vault thrust to an external pier; its own self-weight changes the thrust direction.
- Thrust-line eccentricity, axial force and bending govern the masonry block stresses. Thrust lines must remain within the masonry envelope; edge excursions produce cracking and hinge mechanisms.

### Diaphragm walls — DFW-01

Gerressen and Bi (2019), *Deep and extra deep diaphragm walls*, abstract and §§1–2, proceedings pp. 1–3:

- Diaphragm walls are underground structural elements used for excavation retention, permanent foundation walls and groundwater cut-off barriers.
- The paper outlines panel excavation, cleaning, reinforcement installation and concreting as staged construction operations.
- It does **not** establish the complete soil–wall–strut interaction model or staged groundwater response in the USFO clause; those remain open.

### Double-layer space frames — DBL-01

Chilton, *Space Grid Structures* (2000), Preface and Chapter 1, pp. vii–viii and 1–6:

- The author distinguishes space frames and space trusses by structural action; the generic term space grid may cover both.
- The text describes three-dimensional modular space grids, top/bottom chords, diagonals, and node connections. Chapter 2 is devoted to geometry and multi-layer space grids; Chapter 3 to materials and systems.

### Vierendeel trusses — VIE-01

Young (1937), *Analysis of Vierendeel Trusses*, ASCE publisher abstract, pp. 869–896:

- Defines the Vierendeel/quadrangular truss as a hyperstatic frame of rectangular or trapezoidal panels without diagonal members.
- Specifies rigid member-end connections designed to take moment. This is abstract-level evidence; full paper passage review remains pending.

### CLT walls — TIM-04

Ringhofer, Brandner and Blaß (2018), *Cross laminated timber (CLT): Design approaches for dowel-type fasteners and connections*:

- Introduction, lines 87–91: CLT is a planar structural product with orthogonal layers, carrying in-plane and out-of-plane loads.
- Lines 109–123: describes wall-floor-wall connection lines, angle brackets, hold-downs, shear/uplift transfer, and the role of connections in stiffness, resistance and ductility.
- Lines 118–120: explains that CLT diaphragms provide high in-plane stiffness and resistance, while connections provide much of the system ductility and energy dissipation.

## 8. Outstanding clause coverage

The following definitions still lack sufficient clause-level source extraction: cylindrical shell, barrel vault, spherical and ellipsoidal domes, hyperbolic paraboloid shell, cable-net roof, tree-branching frame. Their current source sets include family context and/or chapter-level TOC locators, but not sufficient inspectable passages for their full operational clauses. The remaining work should prioritize shell theory full text, membrane/cable-net mechanics, tree-branching load-path studies, and complete CLT wall/connection review where the current source scope is too narrow.


## 9. Final targeted shell, cable-net, branching and movable-bridge extractions

### Cylindrical shells and barrel vaults — SH-05

Georg (2015), *Historical Analysis of Arches and Modern Shells*, University of Colorado thesis:

- §3.4.5, pp. 108–109: membrane theory neglects bending and assumes in-plane membrane stresses; it is valid only when load distribution and boundary conditions are compatible.
- §3.4.6, pp. 109–110: classifies shells by Gaussian curvature into synclastic (positive), singly curved (zero) and anticlastic (negative) families. It explains how edge effects propagate differently through these families.
- §4.2, pp. 111–112: defines circular cylindrical shells/barrel vaults as curved slabs cut from a full cylinder, curved in one direction, with straight longitudinal and curved transverse edges.
- §§4.3.1–4.3.4, pp. 113–125: derives membrane resultants, edge corrections and bending-theory comparisons. This directly supports the boundary-sensitive nature of cylindrical shells and barrel vaults.

### Spherical domes and hyperbolic paraboloids — SH-05 and SH-06

- Georg §3.4.6, pp. 109–110, provides the curvature-based shell classes and their edge-effect differences.
- Leet and Uang (2005), §1.5, Figure 1.16, p. 20, shows spherical domes under continuous, closely spaced and widely spaced supports; it identifies compression/tension rings and edge beams as boundary reaction elements.
- The same figure identifies a hyperbolic paraboloid as a shell formed by straight-line generators and requiring edge members to provide reactions for membrane stresses.
- Ellipsoidal domes remain **chapter-locator-only** in this pass: Gohnert's Chapter 6 (pp. 165–214) explicitly treats elliptical domes, but its full chapter text was not accessible. This is not full-text verification.

### Cable-net roofs — NET-01

Barnes (1988), *Form-finding and analysis of prestressed nets and membranes*, publisher abstract, pp. 685–695:

- Directly identifies wide-span cable-net and prestressed membrane roofs.
- Describes dynamic-relaxation form-finding, equilibrium/compatibility and sensitivity to topology, support geometry and prescribed stresses.
- Full equations, cable-net constitutive details and fabrication-patterning passages remain pending because only the abstract was accessible.

### Tree-branching frames — TREE-01

Arslan Selçuk, Gülle and Avinç (2022), *Tree-Like Structures in Architecture*, SAGE Open:

- Abstract and Introduction, lines 107–113: treats trees as structural models for vertical and horizontal load transmission and reviews structural branching columns.
- Case study, lines 143–147 and 195: describes parameterized branching and evaluates alternative branch numbers and forms under horizontal and vertical loading using finite-element analysis.
- The article does not establish a universal node-stiffness or load-sharing law; those remain open research questions rather than definitions to be asserted.

### Bascule bridges — MOV-01

Connecticut DOT, *Railroad Bridge Inspection Manual*, §6.2.6.2, printed pp. 6-116–6-117:

- Defines a bascule bridge as a movable girder or truss span rotating about a horizontal axis.
- Describes counterweights, trunnions, span locks, rolling-lift, Strauss and simple-trunnion configurations.
- The operational sequence distinguishes open, lowering/closing and closed/locked states. This supports USFO's context/state-sensitive classification.


## 10. Complete clause review matrix

A machine-readable review matrix now covers every operational definition, inclusion criterion and exclusion criterion in the 45-form registry. It contains **270 clauses**.

| Review status | Count | Interpretation |
|---|---:|---|
| Partially supported | 43 | At least one inspected source passage supports part of the clause; not proof of the entire clause. |
| Qualified | 32 | Evidence is limited, abstract-level, chapter-locator-only, contextual, or requires qualification. |
| Not reviewed | 60 | No sufficiently specific inspected passage was matched. |
| Not applicable to literature | 135 | The clause is a USFO method or scope rule, not a descriptive literature claim. |

The matrix is in `data/clause_evidence_extraction.json` under `ontology_clause_reviews`. The summary is duplicated per form in `data/form_evidence_audit.json`. A clause marked partially supported is not considered fully validated; its linked evidence only supports the sub-claims explicitly stated in the evidence record.

## 11. Bibliographic corrections

The shell textbook DOI was corrected to its authoritative publisher title and year: Mitchell Gohnert, *Shell Structures: Theory and Application* (2022), rather than the previously recorded alternate title/year. The steel bridge handbook citation now identifies AISC/NSBA as the corporate author. The masonry-vault thesis citation now uses the repository-confirmed title and institutional details without asserting an unverified author string.
