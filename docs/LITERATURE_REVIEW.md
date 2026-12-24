# USFO Literature Review and Evidence Map

Review date: 2026-12-24. Status: initial curated evidence map, not a completed systematic review.

## Synthesis

There is no single universally accepted classification that covers all structural forms. Literature classifies structures by load-carrying mechanism, member type, surface/continuum behaviour, morphology, material, construction, scale, and computational method. USFO therefore uses orthogonal facets and composition relations rather than a single mutually exclusive tree.

## Structural types and special systems

**Ito, M. — Structural Types (EOLSS).** Reviews tension structures, arches, columns/towers, trusses, beams, rigid frames, plane and spatial structures from load-carrying mechanisms. Supports the separation of system typology and action.  
https://www.eolss.net/sample-chapters/c05/E6-37-03-02.pdf

**Bradshaw, R., Campbell, D., Gargari, M., Mirmiran, A., & Tripeny, P. (2002). Special Structures: Past, Present, and Future. Journal of Structural Engineering, 128(6), 691.** Identifies space frames/grids, cable-strut and tensegrity, air-supported/inflated, deployable, cable-net, membrane, geodesic dome, folded-plate and thin-shell structures. Supports dedicated special/lightweight/movable system branches.  
https://doi.org/10.1061/(ASCE)0733-9445(2002)128:6(691)

**Dong (2012) classification reproduced in Computational Design of Indoor Arenas.** Classifies spatial structural types through combinations of plates, beams, bars, cables and membranes, including ribbed shells, beam-string systems, tensegrity, cable domes and membrane systems. Supports compositional hybrid classification.  
https://pure.tudelft.nl/ws/portalfiles/portal/90455970/9789463664233_WEB.pdf

**Structural morphology texts.** Different authors classify by rigidity, stress potential, material, member type or form. This disagreement is evidence against a single-axis ontology.  
https://dokumen.pub/the-tectonics-of-structural-systems-an-architectural-approach-1317518551-9781317518556.html

## Topology optimization

**Deaton, J. D., & Grandhi, R. V. (2014). A survey of structural and multidisciplinary continuum topology optimization: post 2000. Structural and Multidisciplinary Optimization, 49, 1–38. DOI: 10.1007/s00158-013-0956-z.** Reviews density methods (including SIMP), hard-kill methods (ESO), boundary variation (level-set and phase-field), and biologically inspired cellular methods. These belong under generation/optimization methods, not structural system types.  
https://doi.org/10.1007/s00158-013-0956-z

**Wu, J., Sigmund, O., & Groen, J. P. (2021). Topology optimization of multi-scale structures: a review. Structural and Multidisciplinary Optimization, 63, 1455–1480. DOI: 10.1007/s00158-021-02881-8.** Supports separate global, component and material/microstructure scales.  
https://doi.org/10.1007/s00158-021-02881-8

**Topology Optimization: A Review for Structural Designs Under Statics Problems (2024).** Covers linear elasticity and nonlinear phenomena including stress constraints, geometric/material nonlinearity and contact. Supports recording analysis regime independently from optimization method.  
https://pmc.ncbi.nlm.nih.gov/articles/PMC11643539/

**Gao et al. (2020), A Comprehensive Review of Isogeometric Topology Optimization: Methods, Applications and Prospects.** Connects CAD representations and analysis representations; supports treating geometric representation and analysis discretization as separate linked objects.  
https://doi.org/10.1186/s10033-020-00503-w

## Form-finding

**Veenendaal, D., & Block, P. (2012). An overview and comparison of structural form finding methods for general networks. International Journal of Solids and Structures, 49(26), 3741–3753. DOI: 10.1016/j.ijsolstr.2012.08.008.** Compares force density, dynamic relaxation, updated reference strategy and other methods in a common computational framework. Supports a generation-method registry with shared contracts.  
https://doi.org/10.1016/j.ijsolstr.2012.08.008

**Tibert, A. G., & Pellegrino, S. (2011). Review of Form-Finding Methods for Tensegrity Structures. Structural Engineering International, 26(3), 241 onward. DOI: 10.1260/0266-3511.26.3.241.** Classifies kinematic and statical methods, including analytical approaches, nonlinear optimization, pseudo-dynamic iteration, force-density equilibrium and energy minimization. Tensegrity is a system; form-finding is a method.  
https://doi.org/10.1260/0266-3511.26.3.241

## Generative and grammar-based design

**Oval, R., Mesnil, R., Van Mele, T., Baverel, O., & Block, P. (2024). Similarity-driven topology finding of surface patterns for structural design. Computer-Aided Design, 176, 103751. DOI: 10.1016/j.cad.2024.103751.** Uses quad-mesh grammar and topological similarity to explore hybrid patterns and multi-objective trade-offs. Supports discrete topology grammars and topology distance/similarity records.  
https://doi.org/10.1016/j.cad.2024.103751

**Kookalani et al. (2024). Trajectory of building and structural design automation from generative design towards the integration of deep generative models and optimization: A review. Journal of Building Engineering, 110972.** Reviews progression from automation to deep generative models integrated with optimization. AI output remains a candidate requiring independent engineering verification.  
https://www.sciencedirect.com/science/article/pii/S2352710224025403

## Interoperability and standards

**buildingSMART — IFC overview.** IFC is a vendor-neutral data model for built assets, objects, properties, relationships, processes and structural analysis information.  
https://technical.buildingsmart.org/standards/ifc/

**IFC 4.3 Structural Analysis Domain.** Covers planar/spatial analysis models, straight/curved structural curve and surface elements, connections/supports, loads, load groups/cases/combinations and results. The schema has defined scope limits; it should not be assumed to encode all solver mesh topology, detailed stress/strain, dynamic or advanced solver information.  
https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/ifcstructuralanalysisdomain/content.html

## Evidence-to-design decisions

| Finding | USFO decision | Confidence |
|---|---|---|
| Systems classified by load path and member form | Separate SYS and ACT facets | High |
| Hybrids combine member and surface types | Compositional relations and multi-label classes | High |
| Topology optimization has distinct method families | GEN method hierarchy | High |
| Multiscale structures span multiple length scales | SCL facet | High |
| Form-finding varies by equilibrium/network method | GEN methods linked to SYS classes | High |
| Discrete grammars generate structural patterns | Grammar and topology-similarity records | High |
| IFC supports structural analysis but has limits | Loss-aware INT mappings | High |
| No single universal classification appears in this evidence set | Faceted extensible ontology | High |

## Next review work

Expand with dedicated reviews of bridge systems; tall buildings; shells and spatial structures; masonry/historic structures; geotechnical/tunnels; offshore/marine; temporary/deployable; timber/bamboo/reciprocal systems; architected materials/metamaterials; reliability/resilience/progressive collapse; dynamics/vibration control; and jurisdictional standards.

## Limitations

This is a curated initial review using accessible papers, abstracts and schema documentation. It is not PRISMA-style, not exhaustive, and does not establish research novelty. Before publication, verify full text, exact bibliographic metadata, publication status, and the source basis for each class definition.


## Domain expansion sources (v0.2.0)

These references support the new domain taxonomy. Metadata and abstracts were checked during this review; full-text appraisal and class-by-class evidence mapping remain ongoing.

- **BR-01** Lin & Yoda (2017), *Bridge Engineering: Classifications, Design Loading, and Analysis Methods*. Bridge superstructure families. https://www.sciencedirect.com/book/monograph/9780128044322/bridge-engineering
- **BR-02** Huang & Chen (2019), *Cable Structures in Bridge Engineering*, Journal of Bridge Engineering 24(8). https://doi.org/10.1061/(ASCE)BE.1943-5592.0001418
- **BR-03** *Bridge structures under progressive collapse: A comprehensive state-of-the-art review* (2023), Results in Engineering 18, 101090. https://doi.org/10.1016/j.rineng.2023.101090
- **TB-01** Ali & Moon (2007), *Structural Developments in Tall Buildings: Current Trends and Future Prospects*. https://doi.org/10.3763/asre.2007.5027
- **TB-02** Alhaddad et al. (2020), *A comprehensive introduction to outrigger and belt-truss system in skyscrapers*. https://doi.org/10.1016/j.istruc.2020.06.028
- **TB-03** *Diagrid structures for tall buildings: case studies and design considerations* (2012). https://doi.org/10.1002/tal.1029
- **SH-01** Dyvik, Manum & Rønnquist (2021), *Gridshells in Recent Research—A Systematic Mapping Study*. https://doi.org/10.3390/app112411731
- **SH-02** Adriaenssens et al. (eds.) (2014), *Shell Structures for Architecture: Form Finding and Optimization*. https://www.routledge.com/Shell-Structures-for-Architecture-Form-Finding-and-Optimization-1st-Edition/Adriaenssens-Block-Veenendaal-Williams/p/book/9780415840590
- **DP-01** Fenci & Currie (2017), *Deployable structures classification: A review*. https://doi.org/10.1177/0266351117711290
- **DP-02** Moy et al. (2022), *State-of-Art review on deployable scissor structure in construction*. https://doi.org/10.1016/j.istruc.2022.05.084
- **TN-01** Gomez-Jauregui et al. (2023), *Tensegrity Applications to Architecture, Engineering and Robotics: A Review*. https://doi.org/10.3390/app13158669
- **RF-01** *Reciprocal frame design for large-scale timber construction* (2025), Nature Communications. https://www.nature.com/articles/s41467-025-66491-4
- **OF-01** *Review on Fixed and Floating Offshore Structures. Part I: Types of Platforms with Some Applications* (2022). https://doi.org/10.3390/jmse10081074
- **OF-02** *A Comprehensive Review on Design, Monitoring, and Failure in Fixed Offshore Platforms* (2021). https://doi.org/10.3390/jmse9121349
- **MA-01** Boothby (2001), *Analysis of masonry arches and vaults*. https://doi.org/10.1002/pse.84
- **MA-02** *An experimental and numerical study of the strengthening of masonry brick vaults* (2022). https://www.sciencedirect.com/science/article/pii/S2352012422011377
- **MM-01** Wu, Sigmund & Groen (2021), *Topology optimization of multi-scale structures: a review*. https://doi.org/10.1007/s00158-021-02881-8
- **MM-02** *Topology Optimization for Architected Materials Design* (2016), Annual Review of Materials Research 46, 211. https://doi.org/10.1146/annurev-matsci-070115-031826
- **TO-01** Deaton & Grandhi (2014), *A survey of structural and multidisciplinary continuum topology optimization: post 2000*. https://doi.org/10.1007/s00158-013-0956-z
- **FR-01** *Fiber-Reinforced Polymers in Freeform Structures: A Review* (2021). https://doi.org/10.3390/buildings11100481
- **IFC-01** buildingSMART, *IFC 4.3 Structural Analysis Domain*. https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/ifcstructuralanalysisdomain/content.html

### Evidence limitation

These references support broad family identification, not necessarily every subclass in the registry. The new registry entries remain candidate classes until formal definitions, exclusions, and class-specific source triangulation are completed. The review is not PRISMA-style and does not establish novelty.


## Expanded literature update — 24 December 2026

This update adds recent work on topology-aware generative design, structural design automation, deployable-scissor classification, multiscale architected materials, floating offshore wind, and robustness.

### Newly added sources

- Liao & Krishnan (2024), *Deployable scissor structures: Classification of modifications and applications*, Automation in Construction 165, 105547. DOI: https://doi.org/10.1016/j.autcon.2024.105547. Its four axes—member shape, joint location, assembly method, and hybrid system—show that a single label such as “scissor structure” is not a sufficiently discriminating class.
- Kookalani et al. (2024), *Trajectory of building and structural design automation from generative design towards the integration of deep generative models and optimization: A review*, Journal of Building Engineering, 110972. DOI: https://doi.org/10.1016/j.jobe.2024.110972. Supports treating automation, generative models, and optimization as linked but distinct process dimensions.
- Herron et al. (2024), *Latent Diffusion Models for Structural Component Design*, Computer-Aided Design 171, 103707. DOI: https://doi.org/10.1016/j.cad.2024.103707. Demonstrates load-conditioned component generation based on topology-optimization-derived training designs; generated geometry must remain distinct from the generative method and its validation evidence.
- Oval et al. (2024), *Similarity-driven topology finding of surface patterns for structural design*, Computer-Aided Design 176, 103751. DOI: https://doi.org/10.1016/j.cad.2024.103751. Introduces a quad-mesh grammar and a topology-similarity algebra for generating and comparing hybrid surface-pattern topologies. This is especially relevant to USFO's topology representation and class-distance concepts.
- Wu et al. (2024), *A CAD-oriented parallel-computing design framework for shape and topology optimization of arbitrary structures using parametric level set*, Computer Methods in Applied Mechanics and Engineering. DOI: https://doi.org/10.1016/j.cma.2024.117292. Reinforces the need to distinguish geometry/shape optimization from topology change, while linking both to CAD representations.
- Zhu et al. (2025), *Sketch-Guided Topology Optimization with Enhanced Diversity for Innovative Structural Design*, Applied Sciences 15(5), 2753. DOI: https://doi.org/10.3390/app15052753. Adds sketch conditioning and design diversity to the generative/optimization process taxonomy.
- Du et al. (2025), *Real-time generative design of diverse optimized structures with controllable structural complexities and high quality*, Extreme Mechanics Letters, 102321. DOI: https://doi.org/10.1016/j.eml.2025.102321. Uses topological invariants to quantify structural complexity, motivating explicit topology descriptors rather than only visual labels.
- Surjadi & Portela (2025), *Enabling three-dimensional architected materials across length scales and timescales*, Nature Materials 24, 493–505. DOI: https://doi.org/10.1038/s41563-025-02119-8. Highlights the need to represent scale, time-dependent response, and microstructure architecture in architected-material records.
- Pradhan & Boddeti (2025), *Multiscale topology optimization of architected fiber reinforced composites considering manufacturability*, Computer Methods in Applied Mechanics and Engineering 444, 118121. DOI: https://doi.org/10.1016/j.cma.2025.118121. Shows manufacturability must constrain the mapping from optimized architecture to realizable fiber paths.
- Black & Najafi (2024), *Stress-constrained optimization of multiscale structures with parameterized microarchitectures using machine learning*, Structural and Multidisciplinary Optimization 67, 102. DOI: https://doi.org/10.1007/s00158-024-03821-y. Supports explicit microarchitecture parameters and surrogate constitutive models.
- Edwards et al. (2023), *Evolution of floating offshore wind platforms: a review of at-sea devices*, Renewable and Sustainable Energy Reviews 183, 113416. Supports the four broad floating platform families and the importance of stability and mooring concepts.
- *Numerical Methodologies for the Analysis of Horizontal-Axis Floating Offshore Wind Turbines: A State-of-the-Art Review* (2025), Energies 18(1), 22. Adds coupled numerical analysis context for floating structures.
- Hanaor (1993), *Double-Layer Tensegrity Grids as Deployable Structures*, International Journal of Space Structures 8(1–2). DOI: https://doi.org/10.1177/0266351193008001-214. Demonstrates overlap between tensegrity, prestress, and deployability.
- *Robustness versus redundancy of existing structures: critical review and application* (2024), Procedia Structural Integrity 64, 1975–1982. DOI: https://doi.org/10.1016/j.prostr.2024.09.272. Supports keeping robustness and redundancy as distinct mechanical/system attributes.

### Critical synthesis

1. **A taxonomy is not a single hierarchy.** Deployable scissor variants are classified by several independent modifications; offshore floating platforms are often classified by static-stability mechanism; bridge families are commonly classified by structural form/load path. USFO should use orthogonal facets and explicit relations, not force every label into one tree.
2. **Topology deserves its own formal layer.** Recent surface-pattern research treats topology as a combinatorial grammar, while generative-design research uses topological invariants to describe complexity. A geometry-only representation cannot express these distinctions.
3. **Generation method is not structural identity.** SIMP, level-set, diffusion models, sketch-guided optimization, force-flow methods, and grammars can produce candidate structures. Store them as provenance-bearing processes linked to resulting physical/idealized systems.
4. **Scale and time are missing from the six-dimensional core.** Architected materials require nested macro/microstructure descriptions and time-dependent response. Adaptive structures require state transitions. USFO should add scale and state as explicit metadata or linked submodels rather than overloading geometry.
5. **Stability mechanism is a valuable classification axis.** Floating platforms distinguish buoyancy-, ballast-, waterplane-, and mooring/tendon-dominated stability. This is more informative than platform silhouette alone.
6. **Robustness is not redundancy.** They are related but not interchangeable. USFO should represent damage tolerance, redundancy, robustness, resilience, and progressive-collapse behaviour as separate linked mechanical/performance concepts.
7. **Manufacturability is a constraint on realizability.** An optimized architecture is not equivalent to a fabricated structure. Add manufacturing feasibility, process limits, and as-built deviation to the lifecycle/provenance layer.

### Remaining evidence gaps

The new search does not close the gaps in geotechnical/underground systems, dams and retaining structures, seismic isolation and energy dissipation, fire/blast, connection typologies, timber/bamboo joint mechanics, pneumatic systems, bridge movable mechanisms, and structural health monitoring. These require dedicated domain-specific searches and standards review before their subclasses can be promoted beyond candidate status.

### Review limitation

This remains a targeted narrative scoping review. It does not use a registered protocol, duplicate screening, full-text inclusion/exclusion audit, or PRISMA flow diagram. It is suitable for guiding ontology design and identifying evidence gaps, but not for claiming exhaustive coverage or novelty.


## Expanded literature search — 24 December 2026 (v0.4.0)

### Ontology and semantic representation

- **Farghaly, Soman & Zhou (2023), *The evolution of ontology in AEC: A two-decade synthesis, application domains, and future directions*, Journal of Industrial Information Integration 36, 100519.** Review of 142 AEC ontology papers published 2000–2021, organized across ten application domains. This supports a modular ontology approach and highlights that AEC ontologies are fragmented across application areas rather than providing a universal structural-form classification. https://doi.org/10.1016/j.jii.2023.100519
- **Pauen, Frisch & van Treeck (2024), *Integrated representation of technical systems with BIM and linked data: TUBES system ontology*, Automation in Construction 165, 105502.** Demonstrates hierarchical, topological and functional relations in a system ontology. USFO implication: component hierarchy and functional relationships should be explicit, not inferred from geometry alone. https://doi.org/10.1016/j.autcon.2024.105502
- **Venugopal, Eastman & Teizer (2015), *An ontology-based analysis of the industry foundation class schema for building information model exchanges*, Advanced Engineering Informatics 29(4), 940–957.** Identifies semantic ambiguity in IFC entity and relationship mapping; supports loss-aware mappings and explicit definitions. https://doi.org/10.1016/j.aei.2015.09.006
- **Jędrzejewska et al. (2026), *Eurocode Core Ontology: Building the semantic framework for structural design assistants*, Advanced Engineering Informatics 70, 104218.** Formalizes Eurocode 0/1 concepts, actions and partial factors in a modular ontology and demonstrates rule-based verification in a BIM use case. USFO implication: design-code rules and verification claims belong in a separate compliance/evidence layer, not in the structural-form class itself. https://doi.org/10.1016/j.aei.2025.104218

### Generation, geometry and optimization

- **Osanov & Guest (2016), *Topology Optimization for Architected Materials Design*, Annual Review of Materials Research 46, 211–233.** Connects unit-cell architecture, inverse homogenization, manufacturing constraints and multiscale mechanics. USFO implication: microstructure is a distinct scale of structural organization, not merely a material label. https://doi.org/10.1146/annurev-matsci-070115-031826
- **Gao et al. (2020), *A Comprehensive Review of Isogeometric Topology Optimization: Methods, Applications and Prospects*, Chinese Journal of Mechanical Engineering 33, 87.** Supports explicit separation and mapping between CAD geometry, analysis representation and optimization variables. https://doi.org/10.1186/s10033-020-00503-w
- **Bucher et al. (2023), *Performance-Based Generative Design for Parametric Modeling of Engineering Structures Using Deep Conditional Generative Models*, Automation in Construction 156, 105128.** Shows conditional generative models for performance-oriented parametric structural design. USFO implication: generated form, parametric representation, training/design method, objective and verification should be separately recorded. https://www.sciencedirect.com/science/article/pii/S0926580523003886

### Deployable and reconfigurable systems

- **Liao & Krishnan (2024), *Deployable scissor structures: Classification of modifications and applications*, Automation in Construction 165, 105547.** Proposes classification by member shape, joint location, assembly method and hybridization. This is a useful example of a multi-axis subclassification that can be represented as independent attributes rather than a flat tree. https://doi.org/10.1016/j.autcon.2024.105547
- **Fenci & Currie (2017), *Deployable structures classification: A review*.** Reviews classification families and their links through mechanical and structural behaviour. https://doi.org/10.1177/0266351117711290

### Offshore and floating structures

- **Nielsen (2024), *Support Structures for Offshore Wind Turbines*, in Offshore Wind Energy.** Covers bottom-fixed monopiles, jackets, tripods and gravity-based structures, and floating semi-submersibles, TLPs, spars and barges. USFO implication: distinguish foundation/station-keeping condition from platform morphology and support-system type. https://doi.org/10.1017/9781009341455.005
- **Wang et al. (2025), *Review of tension leg platform floating wind turbines: Concepts, design methods, and future development trends*, Ocean Engineering 120587.** Adds platform-form-specific classification and design-method coverage for floating TLP wind turbines. https://www.sciencedirect.com/science/article/pii/S0029801825003026

### Timber, bamboo and masonry

- **Chen, Li & Li (2024), *Self-centering mass timber structures: A review on recent research progress*, Engineering Structures 117474.** Supports separate encoding of material system, post-tensioning/self-centering mechanism and seismic response. https://doi.org/10.1016/j.engstruct.2024.117474
- **Design for adaptability, disassembly and reuse – A review of reversible timber connection systems (2023), Construction and Building Materials 400, 132823.** Demonstrates that connection reversibility and disassembly are lifecycle/design attributes, not simply member or material types. https://www.sciencedirect.com/science/article/pii/S0950061823025394
- **Seixas et al. (2025), *Experimental analysis of ultralight bamboo space frames with flexible joints under sustained loadings*, Structures 110082.** Adds experimental evidence for bamboo space frames with flexible joints; USFO should model joint compliance and sustained-load behaviour rather than treating bamboo as a simple material substitution. https://doi.org/10.1016/j.istruc.2025.110082
- **Como (2017), *Statics of Historic Masonry Constructions*, 3rd ed., Springer.** Covers arches, domes, barrel and cross vaults, piers, walls, buttresses, towers and seismic response. Supports a richer masonry typology linked to thrust, contact, geometry and support conditions. https://doi.org/10.1007/978-3-319-54738-1

### Robustness, failure and lifecycle

- **Felipe, Haach & Beck (2018), *Systematic Reliability-Based Approach to Progressive Collapse*, ASCE-ASME Journal of Risk and Uncertainty in Engineering Systems Part A.** Connects threat-specific damage probability, propagation and identification of key elements. https://doi.org/10.1061/AJRUA6.0000990
- **Kolakkattil, Tsavdaridis & Sanjeevi (2023), *A state-of-the-art review of progressive collapse research and guidelines for single-layer lattice shell structures*, Structures 104945.** Shows that robustness and alternate load paths require system-level and topology-sensitive evaluation. https://doi.org/10.1016/j.istruc.2023.104945
- **Robustness versus redundancy of existing structures: critical review and application (2024), Procedia Structural Integrity 64, 1975–1982.** Distinguishes robustness (tolerance of initial damage without disproportionate collapse) from redundancy (ability to carry load after element loss). USFO should not use these as synonyms. https://doi.org/10.1016/j.prostr.2024.09.272
- **European Commission Joint Research Centre (2024), *Design strategies to prevent disproportionate collapse*.** Describes alternate-load-path and compartmentalization approaches, and direct versus indirect design strategies. https://eurocodes.jrc.ec.europa.eu/sites/default/files/2024-09/20240603_Report_robustness_final_JRC-clean_online.pdf
- **Sensing and monitoring in tunnels: testing and monitoring methods for the assessment of tunnels (2019), Structural Concrete.** Describes tunnel support as ground, lining, or composite ground-lining systems, with system distinctions linked to construction method and long-term behaviour. https://doi.org/10.1002/suco.201900444

## Critical synthesis: what this search changes

1. **The six-part structural model is a good core but not the complete ontology.** Geometry, topology, elements, materials, boundary conditions and mechanics describe a structural idealization. Literature also requires function/purpose, system hierarchy, scale, construction/lifecycle, environmental interaction, state evolution, uncertainty, monitoring and evidence.
2. **Add function and system role as first-class semantic dimensions.** The function/behaviour/structure literature and system-ontology work indicate that a bridge deck, foundation, bracing subsystem, actuator and energy-dissipating device should be distinguishable by role as well as physical form.
3. **Add scale explicitly.** Macrostructure, component, connection, material architecture and unit-cell levels cannot safely be flattened into one topology.
4. **Add state and change semantics.** Deployable and adaptive systems need state transitions; damage and deterioration need time-indexed condition states. Geometry change, topology change and material-state change must be distinct events.
5. **Add robustness and uncertainty as evaluated properties, not intrinsic labels.** Redundancy, robustness, reliability, resilience and safety depend on hazards, initial damage, uncertainty and assessment procedures.
6. **Add construction and lifecycle as linked process models.** Erection sequence, reversible connections, fabrication constraints, inspection, repair and decommissioning may alter feasibility and behaviour but do not define the static structural form.
7. **Add verification evidence separately.** Code checks, numerical analyses, tests, certificates and provenance are claims with scope, assumptions, validity period and evidence links. A class assignment or analysis result is not itself a certificate.

## Revised architecture recommendation

Retain the six-part core as the **physical/analytical structural model**, and add linked modules:

- **Function & role:** intended function, subsystem role, service context, performance requirements.
- **Scale:** system, subsystem, component, connection, material architecture, unit cell.
- **State & transformation:** configuration, deployment state, construction stage, damage state, transition event.
- **Generation & optimization:** grammar, form-finding, FFD, topology/shape/size optimization, AI generation, objectives and constraints.
- **Construction & lifecycle:** fabrication, assembly, erection, inspection, maintenance, repair, reuse and decommissioning.
- **Environment & interaction:** soil, water, wind, waves, temperature, fire, seismic and coupled-field interfaces.
- **Uncertainty & reliability:** random variables, epistemic uncertainty, reliability measures, robustness and resilience assessment.
- **Verification & provenance:** standards, requirements, analyses, experiments, certificates, assumptions, reviewers, source lineage.
- **Interoperability:** IFC/CAD/FEA/knowledge-graph mappings, semantic equivalence, transformation and information-loss declarations.

These modules should be linked by stable identifiers and relations, not forced into one large tuple.

## Research gaps and limitations

- No reviewed source establishes a single universal structural-form ontology spanning all civil, architectural, offshore, geotechnical and architected-material systems.
- The search is targeted and narrative; it is not a reproducible PRISMA review and has not screened every full text.
- Some publisher records provide abstracts or metadata only. Those sources support only the claims stated at abstract level.
- Several domains remain underrepresented in the evidence map: dams and hydraulic structures, retaining systems and deep foundations, bridges by movable/mechanism subtype, fire and blast, fatigue/fracture, seismic isolation, FRP/textile systems, bio-inspired form families, and construction-stage stability.
- Class inclusion/exclusion criteria and cross-domain synonym resolution remain the main ontology engineering workload.
- No novelty claim is justified by this review. A novelty assessment would require a systematic comparison with existing structural classification schemes, ontologies, product models and domain taxonomies.

