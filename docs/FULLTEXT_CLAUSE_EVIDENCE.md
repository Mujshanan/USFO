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
