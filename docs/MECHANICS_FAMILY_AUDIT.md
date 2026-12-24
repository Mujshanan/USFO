# Mechanics-oriented structural family audit (USFO v0.4.1)

## Purpose and status

This is the first definition-level audit of seven foundational mechanics-oriented families. It is a cross-cutting classification layer, not a mutually exclusive partition of all structures. Machine-readable definitions are in `data/mechanics_families.json`.

## 1. Critical finding: these labels are not one clean partition

Engel-style classifications distinguish form-active, vector-active, section-active and surface-active systems by dominant load transfer. They are useful first-order descriptors, but not perfectly orthogonal:

- **Form-active** describes equilibrium between geometry, loading, prestress and supports.
- **Vector-active** describes predominantly axial member action in a discrete network.
- **Section-active** describes resistance through cross-sectional resultants, notably bending and shear.
- **Surface-active** describes membrane and in-plane shear action over a surface.
- **Bending-active** describes an intentional elastic deformation/form-generation mechanism; it is a cross-cutting descriptor, often within section-active.
- **Hybrid** describes interaction between significant mechanisms.
- **Mechanism/adaptive** describes kinematic mobility and state change, not a force-transfer family.

USFO must not force all seven into one exclusive parent-child tree.

## 2. Context-dependent classification rule

For a structural system S, define the classification context

\[
\\kappa=(\\ell,\\sigma,\\mathcal L,\\mathcal B,\\mathcal I),
\]

where level, state, load case, boundary/support conditions and analysis idealization are specified. A mechanics descriptor is a predicate C_i(S | kappa), not an unconditional property of the bare shape. Primary and secondary mechanisms should be recorded; no universal percentage threshold for 'dominant' is imposed.

## 3. Family definitions

### 3.1 Form-active

**Definition:** Equilibrium form and supports route dominant actions mainly through axial tension or compression, with bending/shear ideally absent or secondary.

**Include:** cables and membranes in tension; funicular arches and vaults in compression, provided the form is compatible with stated loading and boundary conditions.

**Exclude:** curved beams resisting primarily by bending; curvature alone is not evidence.

**Required metadata:** load case, prestress, supports/anchorage, form-finding method, and bending departures.

### 3.2 Vector-active

**Definition:** Discrete skeletal systems whose members carry primarily axial tension/compression and whose network connectivity provides global equilibrium and stability.

**Include:** pin-jointed trusses, space trusses and axial lattices where member bending is negligible or secondary.

**Exclude:** rigid frames with significant bending; kinematically unstable pin-jointed layouts; meshes whose stable axial load path is not established.

**Required metadata:** graph/connectivity, joint idealization, axial/bending assumptions, geometric stability and buckling checks.

### 3.3 Section-active

**Definition:** Systems whose main resistance is expressed through cross-sectional force resultants and stress distributions, commonly bending and shear with axial force and torsion.

**Include:** beams, girders, moment frames, grillages and beam-column systems.

**Exclude:** purely axial truss idealizations; membrane-dominant surface systems.

**Required metadata:** section properties, member theory, joint stiffness, section resultants and second-order assumptions.

### 3.4 Surface-active

**Definition:** Plate, shell or surface systems transferring load mainly through in-plane membrane forces and in-plane shear over a two-dimensional domain.

**Include:** membrane-dominant shells, thin shells and folded plates where membrane/shear action is primary.

**Exclude:** flat plates/slabs dominated by transverse bending; thin appearance alone does not qualify.

**Required metadata:** surface geometry/curvature, membrane and bending resultants, edge conditions, imperfections and load case.

### 3.5 Bending-active

**Definition:** Initially straight or planar elastic elements are deliberately bent to generate or stabilize the intended geometry; stored bending energy and elastic compatibility are integral.

**Include:** bending-active timber gridshells and bent-rod/textile hybrids.

**Exclude:** naturally curved rigid members; ordinary service-load beam bending that does not generate the designed form.

**Classification note:** an overlay/subfamily, often associated with section-active mechanics, not a replacement for the load-transfer classes.

### 3.6 Hybrid

**Definition:** Two or more mechanically significant load-transfer mechanisms or subsystems interact through identifiable interfaces.

**Include:** cable-stayed girders, beam-string systems, cable-membrane roofs with compression rings, frame-wall systems and interacting composite systems.

**Exclude:** mere material plurality; incidental secondary stresses; undefined residual categories.

**Required metadata:** subsystem IDs, interface relations, force sharing and compatibility assumptions.

### 3.7 Mechanism/adaptive

**Definition:** An assembly has intentionally variable configuration through joints, linkages, compliant elements or actuators. This is a kinematic/state descriptor, not itself a load-transfer class.

**Include:** scissor linkages, folding plates, deployable masts, transformable roofs and actuated adaptive trusses.

**Exclude:** ordinary elastic deformation; non-designed graph mobility; deployment without state-specific stability assessment.

**Required metadata:** configuration variables, mobility/constraints, actuation, locking/prestress, state transitions and adequacy in deployed and transitional states.

## 4. Cross-family distinctions

| Confusion | Distinction |
|---|---|
| Curved = form-active | Form-active requires a compatible equilibrium force path. |
| Truss-like mesh = vector-active | Requires axial member mechanics and stable connectivity. |
| Thin surface = surface-active | Requires membrane/in-plane shear dominance. |
| Bending-active = bending-dominated | Bending-active refers to deliberate elastic bending to create form. |
| Hybrid = multiple materials | Hybrid means multiple significant mechanisms/subsystems. |
| Deployable = stable structure | Mobility, deployed stability and transition-state capacity are separate. |

## 5. Literature synthesis

- **Engel, Structure Systems (2004):** foundational four-way load-transfer vocabulary; useful as a high-level descriptor, not a complete ontology.
- **Richstein & Schröder (2024):** structure is described through mission, function and geometry; topology, shape and dimensioning are distinguished. DOI: https://doi.org/10.3390/designs8010008
- **Kaveh (2014):** skeletal systems as member-node assemblies linked to graph theory. DOI: https://doi.org/10.1007/978-3-319-02964-1_1
- **Tension roofs and bridges (2001):** tension systems combine cables/membranes with compression and flexural subsystems. DOI: https://doi.org/10.1016/S0143-974X(01)00027-X
- **Eslami et al. (2025):** load-transfer descriptors extended to foundations and ground systems, including vector-, section-, surface- and block-acting types. DOI: https://doi.org/10.1002/dug2.12146
- **Vorstermans (2018):** bending-active textile hybrids; a university thesis, useful for terminology but not peer-reviewed review evidence.

## 6. Implementation rules

1. Store mechanics families as multi-label descriptors tied to a declared context.
2. Separate mechanics from geometry, material, element type, construction and generation.
3. Permit primary and secondary mechanisms; do not assume exclusivity.
4. Record system hierarchy level, state, load case and idealization.
5. Use hybrid only where multiple mechanisms are significant and interaction is represented.
6. Treat mechanism/adaptive as a kinematic overlay with state-specific structural verification.
7. Keep descendant taxonomy records at candidate status until individually defined and evidenced.

## 7. Limits and next audit

This audit defines family-level semantics. It does not validate every descendant (Pratt, Warren, diagrid, cable dome, groin vault, scissor subtype, etc.). Those need individual definitions and distinction tests. Quantitative thresholds for dominant action are context-dependent; record response measures and rationale rather than inventing a universal percentage.

## References

- Engel, H. (2004), *Structure Systems*, 2nd ed., Hatje Cantz.
- Richstein, R. & Schröder, K.-U. (2024), *Characterizing the Digital Twin in Structural Mechanics*, Designs 8(1), 8. https://doi.org/10.3390/designs8010008
- Kaveh, A. (2014), *Computational Structural Analysis and Finite Element Methods*, Springer, Chapter 1. https://doi.org/10.1007/978-3-319-02964-1_1
- *Tension roofs and bridges* (2001), Journal of Constructional Steel Research 57(11), 1123–1140. https://doi.org/10.1016/S0143-974X(01)00027-X
- Eslami, A. et al. (2025), *Form and load transfer aspects of foundation systems*, Deep Underground Science and Engineering 5(1), 176–192. https://doi.org/10.1002/dug2.12146
- Vorstermans, R. (2018), *Design and construct of a bending-active textile hybrid*, TU/e MSc thesis. https://pure.tue.nl/ws/portalfiles/portal/108402738/Vorstermans_0806099.pdf