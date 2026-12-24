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
