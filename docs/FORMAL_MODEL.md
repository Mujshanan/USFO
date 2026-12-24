# Formal structural-system model (USFO v0.3.0)

## Purpose and status

This specification defines a common, extensible representation for structural systems across skeletal, surface-active, form-active, mass-continuum, hybrid, deployable, adaptive, geotechnical, offshore, and architected-material domains. It is an ontology/meta-model and data contract, not a complete mechanical theory and not a finite enumeration of all structures.

The model is optional in the existing design-record schema. Existing records remain valid; new records may add `design.structural_model`.

## 1. Six-dimensional core

Represent a structural system as

\[
\mathcal S = (G,T,E,M,B,\mathcal M)
\]

with:

- **Geometry \(G\):** an embedded geometric realization: points, curves, surfaces, solids, implicit fields, or parametric descriptions. Geometry records shape, dimension, coordinate frame, parameters, and geometric invariants.
- **Topology \(T\):** the incidence and connectivity structure independent of metric embedding. It may be a graph, hypergraph, cell complex, simplicial complex, or continuum-domain topology. Store incidence, adjacency, connected components, and (where meaningful) Betti numbers.
- **Elements \(E\):** typed structural entities and interfaces: members, surfaces, solids, connections, supports, foundations, actuators, sensors, continuum regions, and void boundaries. Elements link to geometry, topology, and material identifiers.
- **Materials \(M\):** material families and constitutive descriptions, including symmetry class, constitutive parameters, spatial distribution, and time dependence.
- **Boundary/loading conditions \(B\):** supports, constraints, loads, prestress, contact, imposed displacement, environmental interfaces, and initial conditions. Conditions target element identifiers rather than relying on positional ordering.
- **Mechanics \(\mathcal M\):** the mechanical idealization and behaviour: dominant actions, load paths, equilibrium assumptions, stability modes, dynamic behaviour, and failure modes.

The six dimensions are complementary, not interchangeable. The same topology can have different geometries; the same geometry can be discretized with different topologies; and the same geometric/topological system can behave differently under different materials, connections, prestress, and boundary conditions.

## 2. Mathematical interpretation

Let \(X\) be a structural domain and \(\iota:X\rightarrow\mathbb R^d\) an embedding (or a collection of compatible embeddings). Then \(G\) describes \(\iota(X)\) and its geometric fields. Let \(T=(V,C,\partial)\) denote an incidence structure with entities \(V\), cells \(C\), and boundary/incidence operator \(\partial\). For graph-like systems, this specializes to \(T=(V,E_T)\).

Let \(E=\{e_i\}\) be typed physical or idealized components, and let \(a:E\rightarrow M\) assign material models. Boundary data are represented by a set \(B\) of typed conditions and target relations. The mechanical model is a family of governing relations

\[
\mathcal R(q,\dot q,\ddot q;G,T,E,M,B)=0,
\]

where \(q\) denotes generalized configuration/state variables. This notation deliberately leaves the governing equations solver- and domain-dependent: linear elasticity, plasticity, cable equilibrium, shell theory, contact, soil-structure interaction, fluid-structure interaction, and discrete mechanisms do not share one universal constitutive equation.

## 3. Composition and hybrid systems

A hybrid system is not forced into a single exclusive class. Represent it as components \(\mathcal S_i\) plus explicit relations:

\[
\mathcal S_{hybrid}=\left(\{\mathcal S_i\}_{i=1}^n,\;R_c\right),
\]

where \(R_c\) records relations such as `part_of`, `connected_to`, `supports`, `coupled_to`, and `shares_boundary_with`. This permits, for example, a cable-supported roof to contain cable, membrane, compression-ring, anchorage, and support subsystems without flattening their distinct mechanics.

## 4. Time-varying and reconfigurable systems

For deployable, adaptive, morphing, floating, damage-evolving, or construction-stage systems, the model may include a state descriptor \(z(t)\):

\[
\mathcal S(t)=\big(G(t),T(t),E(t),M(t),B(t),\mathcal M(t);z(t)\big).
\]

A changing state does not automatically imply a changing topology. The representation must explicitly record whether an operation changes geometry only, connectivity, component identity, material state, or boundary conditions. State transitions and actuation histories belong in provenance or state records.

## 5. Classification semantics

A class assignment is a claim about a model, not a proof of adequacy. Each class should ultimately carry:

1. a stable identifier and facet;
2. a concise definition;
3. inclusion criteria;
4. exclusion criteria and near-neighbour distinctions;
5. source references and evidence status;
6. version and provenance.

Use evidence labels consistently: `candidate` means proposed for review; `literature-supported` means a source supports the family or distinction; `definition-reviewed` means the criteria have been checked; `validated` should be reserved for classes with documented tests or expert review. A class name alone must not imply that all members satisfy a design code.

## 6. Separation of concerns

The core six-tuple describes the structural system. Keep the following as linked, optional records rather than adding them as mandatory core dimensions:

- **Generation:** parametric rules, FFD, graph grammars, optimization, form-finding, AI methods.
- **Construction/lifecycle:** fabrication, erection, assembly, maintenance, deterioration, repair, decommissioning.
- **Analysis discretization:** finite-element mesh, solver element types, numerical settings, convergence and results.
- **Verification/certification:** requirements, assumptions, evidence, code checks, review, certificate validity and invalidation.
- **Interoperability:** IFC/CAD/solver mappings, transformation rules, loss declarations, and round-trip tests.

This separation prevents a numerical mesh from being mistaken for the physical topology, a generation algorithm from being mistaken for the resulting structure, or a successful analysis run from being mistaken for a verified design.

## 7. Conformance and consistency rules

A conforming `structural_model` record must provide all six core dimensions. At minimum:

- every element has a unique `element_id` within its model;
- every condition has a unique `condition_id`;
- element references to geometry, topology, or materials resolve when those referenced registries are supplied;
- condition targets resolve to element identifiers when target lists are supplied;
- composition relations reference existing component identifiers;
- geometry dimension is distinct from embedding dimension;
- topology representation is declared independently of geometric representation;
- state-dependent records identify the state or revision to which they apply.

The JSON Schema enforces the record shape. Cross-reference resolution, uniqueness, physical plausibility, equilibrium, stability, and code compliance require separate semantic or engineering validation.

## 8. Interoperability boundary

IFC Structural Analysis Domain provides useful exchange concepts for structural items, members, connections, loads, supports, and analysis models, but it is not treated as the complete USFO ontology. USFO should map to IFC where semantics align and explicitly record extensions or information loss where they do not. Solver-specific meshes and results remain linked analysis artifacts.

## 9. Evidence and references

- Kadolsky, *Towards a System Ontology for Multi-System Analysis* (2014): motivates explicit system structure, relationships, constraints, boundary conditions, behaviour, and composition beyond geometry-only models. https://tu-dresden.de/bu/bauingenieurwesen/cib/ressourcen/dateien/publikationen/forschungsberichte/resrep2014.pdf?lang=en
- buildingSMART, *IfcStructuralItem*: defines structural members/connections as analysis idealizations and describes topology representations for structural items. https://standards.buildingsmart.org/IFC/RELEASE/IFC4/ADD1/HTML/schema/ifcstructuralanalysisdomain/lexical/ifcstructuralitem.htm
- buildingSMART, *IfcStructuralAnalysisModel*: structural analysis model entity and its assignments. https://standards.buildingsmart.org/IFC/RELEASE/IFC4/ADD1/HTML/schema/ifcstructuralanalysisdomain/lexical/ifcstructuralanalysismodel.htm
- Gan et al. (2022), *BIM-based graph data model for automatic generative design of modular buildings*: explicit spatial, topological, and geometric entities in graph-based design data. https://doi.org/10.1016/j.autcon.2021.104062
- Jędrzejewska et al. (2026), *Eurocode Core Ontology*: an example of machine-interpretable engineering semantics and ontology integration. https://doi.org/10.1016/j.aei.2025.104218

These references motivate the representation choices; they do not validate every USFO class or establish novelty.
