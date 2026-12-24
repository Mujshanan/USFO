# USFO — Universal Structural Form Ontology

Status: research draft, v0.1.0. Scope: load-bearing structures across buildings, bridges, civil infrastructure, spatial/lightweight structures, offshore, temporary, deployable, and adaptive systems.

## Purpose

USFO is a faceted, extensible ontology for describing, composing, generating, analyzing, optimizing, verifying, and exchanging structural forms. “All possible” forms cannot be finitely enumerated: geometric spaces are continuous, topology and assemblies are combinatorial, and new materials and construction methods emerge. USFO therefore defines extensible facets and relationships rather than claiming a closed exhaustive list.

## Design principles

1. Keep geometry, topology, element, system, action, material, scale, construction, generation, analysis, verification, use, and interoperability distinct.
2. Permit multi-label classification and cross-facet composition.
3. Separate physical/as-built models from idealized analytical models and discretizations.
4. Separate structural systems from the methods used to generate or analyze them.
5. Distinguish class identifiers from design-instance identifiers.
6. Tie every analysis and certificate to an exact model revision, assumptions, solver settings, and evidence.
7. Report information loss, approximation, and unsupported concepts in format conversions.
8. Mark each concept established, proposed, deprecated, or under review; retain source evidence.
9. Permit extensions without redefining canonical identifiers.
10. Taxonomy membership is not proof of structural adequacy.

## Top-level facets

| Namespace | Facet | Scope |
|---|---|---|
| GEO | Geometry/morphology | Dimensionality, curvature, shape, representation |
| TOP | Topology | Connectivity, adjacency, holes, graph/cell structure, material layout |
| ELM | Elements | Physical and idealized load-bearing components |
| SYS | Systems | Assemblies and structural system families |
| ACT | Structural action | Load path and mechanical action |
| MAT | Materials | Material family and constitutive behaviour |
| SCL | Scale/hierarchy | Microstructure through infrastructure network |
| CON | Construction/lifecycle | Fabrication, assembly, deployment, adaptation, degradation |
| GEN | Generation/design | Form-finding, parametric modelling, optimization, AI |
| ANA | Analysis | Static, dynamic, nonlinear, stability, multiphysics |
| VER | Verification/evidence | Verification, validation, code checks, certificates, provenance |
| USE | Application | Buildings, bridges, towers, tunnels, offshore, etc. |
| INT | Interoperability | Exchange schemas, mappings, transformations |

## GEO — geometry and morphology

Dimensionality: 0D point-like; 1D linear; 2D planar; 2D curved surface; 3D volumetric; hybrid-dimensional.

Shape families: linear, curvilinear, planar, single-curvature, synclastic, anticlastic, ruled, developable, folded, faceted, rotational, translational, radial, concentric, spiral, helical, branching, dendritic, freeform, regular, irregular, periodic, quasi-periodic, aperiodic, symmetric, asymmetric, hierarchical, self-similar, discrete, continuous, hybrid.

Representations: analytic geometry, curves, surfaces, solids, NURBS, B-rep, polygon mesh, subdivision surfaces, voxel grids, finite-element meshes, implicit fields, signed-distance fields, level sets, point clouds, procedural representations. Representation is not system type: a shell may be represented by NURBS, mesh, or FE elements.

## TOP — topology

Discrete: graph, directed graph, multigraph, hypergraph, tree, forest, cycle network, planar graph, spatial graph, quad mesh, triangle mesh, tetrahedral complex, cell complex, simplicial complex, modular graph, hierarchical graph.

Patterns: grid, triangulated, tetrahedral, Voronoi, Delaunay, honeycomb, cellular, branching, radial, ring, diagrid, geodesic, space-frame, cable-net, tensegrity connectivity, hybrid.

Continuum/material topology: connected or disconnected domains, holes, cavities, tunnels, handles, solid/void distribution, density fields, level-set boundaries, phase fields, homogenized layouts, periodic/graded lattices, architected materials.

## ELM — structural elements

Line elements: tie, cable, hanger, tendon, strut, column, post, pile, beam, girder, joist, rafter, lintel, arch rib, brace, truss member, stiffener, rail, connector.

Surface elements: plate, slab, wall, diaphragm, deck, folded plate, membrane, shell, liner, web, flange idealization.

Volume/continuum: solid, block, masonry unit, foundation volume, soil/rock continuum, cellular solid, lattice material, graded material region.

Connections/boundaries: pinned, rigid, semi-rigid, sliding, moment, shear, axial, bearing, contact, frictional, bolted, welded, bonded, prestressed, mechanical joints; supports, foundations, anchors. Physical detail and analytical idealization are separate properties.

## SYS — structural systems

### Skeletal/member-based
Beam/girder systems; column/post systems; moment-resisting, braced, portal and rigid frames; planar trusses and space trusses; Pratt, Howe, Warren, bowstring, Vierendeel, lenticular and hybrid trusses; grillage; grids; single-/double-/multi-layer space frames; geodesic and polyhedral frames; diagrid; exoskeleton; megaframe; tube, bundled tube, outrigger, superframe; tree and branching systems.

### Form-active
Arches (fixed, hinged, tied, ribbed, network); vaults (barrel, groin, ribbed, fan, cloister); funicular compression networks; cable-supported and suspension systems; cable-stayed systems; cable nets; prestressed cable grids.

### Surface-active
Plates and slabs; folded plates; cylindrical, spherical, conical, ellipsoidal, hyperbolic-paraboloid, toroidal and freeform shells; gridshells (single-layer, double-layer, ribbed, lamella); prestressed membranes; pneumatic, air-supported and air-inflated structures; fabric/cable hybrids.

### Mass and continuum
Load-bearing masonry and blockwork; concrete walls and cores; massive piers, abutments and gravity structures; solid and cellular continua; soil-structure and rock-structure systems.

### Hybrid/composite
Frame-wall; beam-slab; arch-truss; cable-truss; beam-string; cable-membrane; cable-strut; tensegrity; steel-concrete, timber-concrete and FRP-concrete composites; skeletal-surface-continuum hybrids.

### Special, movable and adaptive
Deployable, foldable, retractable-roof, kinematic, transformable, inflatable, temporary, demountable, reusable, adaptive, morphing, floating, offshore and submerged systems.

## ACT — structural action

Axial tension, axial compression, flexure, shear, torsion, warping, membrane tension/compression, plate bending, shell membrane action, arching/thrust, cable action, contact, bearing, and coupled/composite action. Actions vary by region, load case, and analysis state; do not force a single action label on a whole structure.

## MAT — materials

Families: stone, earth, soil, masonry, timber, bamboo, engineered wood, plain/reinforced/prestressed/precast/fibre-reinforced concrete, cast/wrought iron, carbon/stainless/weathering steel, aluminium, titanium, glass, polymers, FRP/GFRP/CFRP/aramid composites, textiles, fabrics, cables, ropes, membranes, geosynthetics, hybrids, layered/sandwich, cellular, functionally graded and architected materials.

Constitutive behaviour: linear/nonlinear elastic, isotropic, orthotropic, anisotropic, viscoelastic, viscoplastic, plastic, hyperelastic, damage, fracture, creep, shrinkage, fatigue, rate-dependent, temperature-dependent, hysteretic. Material family and constitutive model are separate.

## SCL — scale and hierarchy

Microstructure; material; cross-section; member; connection; component; subassembly; subsystem; whole structure; building/infrastructure asset; network/territorial system. Support nested assemblies and cross-scale links.

## CON — construction and lifecycle

Cast-in-place, precast, prefabricated, modular; cut, machined, rolled, bent, welded, bolted, cast, forged; additive manufacturing, robotic fabrication; woven, knitted, braided, folded, inflated; incremental, segmental, balanced-cantilever, slip-form, cable-erected; assembled, monolithic, hybrid; deployable, demountable, reusable, relocatable; adaptive, repairable, replaceable, retrofit; deterioration, corrosion, fatigue, damage, strengthening, decommissioning. Construction sequence and temporary states are relevant where they affect structural response.

## GEN — generation and design methods

Sizing, shape, topology, layout, material, cross-section, thickness, prestress, connection and construction-sequence optimization.

Form-finding: force density, dynamic relaxation, updated reference strategy, thrust-network analysis, graphic statics, hanging-chain/inverted form, membrane relaxation, energy minimization, and kinematic/statical tensegrity methods.

Computational generation: parametric, constraint-based and procedural modelling; graph grammars; cellular automata; L-systems; subdivision; Voronoi/Delaunay; field-based generation; FFD; morphing; rule-based synthesis.

Optimization: gradient/sensitivity-based, mathematical programming, SIMP/density, homogenization, hard-kill/ESO/BESO, level-set, phase-field, evolutionary/genetic/swarm/heuristic, Bayesian, surrogate-assisted, robust, reliability-based, multi-objective and multiscale.

AI-assisted: generative models, learned surrogates, inverse design, reinforcement learning, agents, retrieval-grounded assistance, physics/ML hybrids. AI output is a candidate, not verified engineering evidence.

## ANA — analysis

Static linear/nonlinear; geometric and material nonlinearity; contact, friction, impact; eigenvalue/nonlinear buckling; modal, harmonic, transient, response-spectrum, time-history dynamics; seismic, wind, blast, fire, thermal; fatigue, fracture, creep, shrinkage, durability; soil-structure and fluid-structure interaction; multiphysics; construction-stage; probabilistic/reliability; reduced-order and surrogate models. Record solver, version, elements, mesh, convergence, tolerances, load cases, and assumptions.

## VER — verification and provenance

Separate numerical verification, physical validation, design-code checking, professional/authority certification, and evidence. A verification record references exact design revision/hash, geometry/topology/material, loads/combinations, boundary and connection assumptions, code and edition, solver/version/settings, checks/results/tolerances/limitations, reviewer, date, and evidence.

A certificate is not transferable because two designs look similar. A revision requires impact assessment against the certificate's assumptions and verified properties. “Certificate continuity” is a claim to be demonstrated, not presumed.

## USE — application domains

Buildings, bridges, towers, long-span roofs, stadiums, industrial structures, dams, retaining structures, foundations, tunnels, underground works, offshore platforms, marine structures, temporary works, transport infrastructure, energy infrastructure, special structures.

## INT — interoperability

Map to IFC, STEP, IGES, B-rep, NURBS, meshes, point clouds, solver-native formats, JSON/YAML/CSV, CAD/BIM APIs. Each mapping records source/target concepts, transformation, units, coordinate systems, semantic loss, approximation, unsupported concepts, and round-trip status.

## Relationships

is_a; part_of; has_part; connected_to; supports; supported_by; made_of; has_material_model; generated_by; derived_from; constrained_by; analyzed_by; verified_by; mapped_to; approximates; replaces; intersects; adjacent_to; equivalent_under.

## Instance record

A design instance is a multi-facet, revision-aware object containing: unique design ID and revision; class IDs by facet; geometry and topology references; elements and connections; material assignments and constitutive models; loads, cases, combinations, supports and constraints; generation method and inputs; analysis runs; verification records; provenance and content hashes.

## Open research questions

1. Define structural identity when topology/load path changes continuously.
2. Identify useful topological invariants for engineering equivalence.
3. Unify discrete member systems and continuum structures without semantic loss.
4. Represent uncertainty and model-form error.
5. Prove certificate applicability across geometry, topology, material and load changes.
6. Compose structural grammars while preserving constructability and feasibility.
7. Link material microstructure topology to global structural topology.
8. Identify lossless IFC and solver mappings and where extensions are needed.

## Non-goals

USFO is not a building code, solver, design approval, or safety certificate. It does not replace jurisdiction-specific standards or responsible engineering review.
