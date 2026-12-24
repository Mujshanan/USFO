# Structural form catalogue

The machine-readable catalogue is maintained in [form_classification_matrix.json](../data/form_classification_matrix.json) and exported to [CSV](../data/form_classification_matrix.csv).

## Coverage added in this expansion

The representative set now includes box-girder, cable-stayed and suspension bridges; diagrid towers; folded-plate shells and cable-net roofs; masonry arches; reciprocal frames; fixed offshore jackets; segmental tunnel linings; glulam arches; and auxetic lattices.

## Classification rules

- A form is a cross-facet bundle, not a single geometry label.
- Mechanics assignments depend on hierarchy, state, load case, boundary conditions and analysis idealization.
- Material and element lists are representative, not exhaustive.
- Every record marks incomplete project context explicitly.
- A provisional crosswalk is not evidence of structural adequacy, code compliance or a verification certificate.

## Extension protocol

New entries must use stable form IDs, resolve every referenced class and mechanics-family ID, include all required facets, state the classification basis, and remain provisional until project-specific context and independent review are supplied.

## Additional archetype coverage

The expanded matrix adds Warren and Vierendeel trusses, double-layer space frames, tube-in-tube towers, extradosed and bascule bridges, cylindrical shells, ellipsoidal domes, air-supported roofs, flying buttresses, tension-leg and floating-wind platforms, diaphragm-wall excavations, CLT walls, TPMS lattices, tree-branching frames and morphing frames. These remain provisional crosswalks, not exhaustive definitions or design approvals. Mechanics assignments depend on hierarchy, state, load case, boundary conditions and analysis idealization.

## Definition registry

Operational definitions are maintained separately in [form_definitions.json](../data/form_definitions.json), with a JSON Schema at [form_definition.schema.json](../schema/form_definition.schema.json). Each of the 45 matrix entries has a preferred label, definition, broader-group link, aliases, inclusion and exclusion criteria, related-form slot, provenance references and classification cautions. The group hierarchy is separate from the mechanics-family facet: a taxonomic parent is not a load-transfer claim.

### Evidence and interpretation

- References support the relevant structural family, terminology or mechanics concepts; they do not automatically validate every clause in a USFO definition.
- Definitions are operational ontology syntheses, not copied source definitions or design rules.
- Aliases are retrieval terms and do not imply exact equivalence in every jurisdiction or technical context.
- A broader group is a classification parent, not necessarily a physical component/subassembly relationship.
- Related-form links are reserved for explicit non-hierarchical relations; empty lists mean no relation has yet been curated.
- Definitions remain research-draft and require primary-source review before normative use.
