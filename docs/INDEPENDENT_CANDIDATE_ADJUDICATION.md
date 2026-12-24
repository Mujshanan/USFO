# Independent candidate adjudication — mechanics and ontological level

**Status:** provisional research adjudication; not a final independent-type count.

## Purpose

This file classifies the 55 normalized terms in `data/independent_structural_type_inventory.json` by ontological level and provisional load-transfer behavior. It prevents element names, geometric variants, bridge applications, assemblies and broad families from being counted as equivalent independent structural types.

## Decision rule

A term is assigned to its actual level: family, subtype, variant, component, assembly, application, hybrid category or unresolved. An independent type requires a reproducible distinction in predominant resistance/load-transfer behavior under an explicit context:

`context = (hierarchy level, structural state, load case, boundary conditions, analysis idealization)`.

The assigned mechanism is provisional. It is not a substitute for source-page verification or structural analysis of a particular realization.

## Key findings

- **Components:** cables, beams, columns/struts, ties/hangers.
- **Broad families:** arches, vaults, domes, shells, beams, slabs/plates, membranes, cable nets, trusses, space frames, rigid frames, walls, grids and tensegrity.
- **Mechanically meaningful subtypes/configurations:** funicular arch, deep beam, folded plate, pneumatic membrane, stressed-ribbon bridge, spatial truss and shear wall.
- **Variants/support arrangements:** catenary as an equilibrium curve, Gerber/cantilever beam arrangement and continuous beam.
- **Applications:** cable-stayed, suspension, beam/cantilever and arch bridges; towers; dams; retaining systems.
- **Assemblies:** cable-supported bridge deck, foundation/support system, floor/roof assembly and tented structure.
- **Unresolved from label alone:** dish roof and layered/stratified structure.

## Counting consequence

No candidate is promoted to a separately counted independent type in this first pass. The 55-term inventory is heterogeneous, and available source evidence is mostly contents-level rather than page-level. The article's “at least 83” remains a separate reported count and is not used as a target.

## Evidence limitations

The adjudication inherits source IDs and source-level locators from the candidate inventory. Those locators establish where a source discusses a concept at the available level; they do not prove every mechanics statement here. A subsequent evidence pass must inspect exact pages, record precise locators and test borderline cases against the same context tuple.

## Ontological consequence

USFO should represent structural form as a multi-level ontology, not a flat list. A realization has geometry and topology, components, assemblies, interacting resistance mechanisms and a context-dependent dominant mechanism. The same named form can change classification when load case, supports, structural state or analysis idealization changes.
