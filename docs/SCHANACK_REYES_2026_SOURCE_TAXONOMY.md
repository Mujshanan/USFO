# Schanack–Reyes 2026 source taxonomy transcription and crosswalk

**Status:** Full-text annex transcription, research draft  
**Source:** Schanack & Reyes (2026), *Clasificación taxonómica de los tipos de estructuras*, *Informes de la Construcción*, 78(583), 7240. DOI [10.3989/ic.7240](https://doi.org/10.3989/ic.7240). Open access, CC BY 4.0.

## 1. Why this benchmark matters

The authors report **at least 83 structural types** identified across the literature. Their taxonomy uses:
- Kingdom: Structures.
- Phyla: Basal and reticulated.
- Classes in each phylum: tension, flexure and compression.
- Dimensional orders: 1D, 2D and 3D.
- Families and types.
- Explicit evolutionary relationships between some forms.

The authors distinguish predominant resistance phenomenon from secondary local actions and require case-by-case assignment. Mixed compression, tension and flexure occur in many real systems (§4, pp. 8–9).

## 2. Full-text extraction

The machine-readable transcription is `data/source_taxonomy_schanack_reyes_2026.json`.

It preserves:
- the original Spanish label;
- an English working translation;
- taxonomic parent;
- basal/reticulated branch;
- predominant resistance class;
- dimensional order;
- source section/page/figure locator;
- node kind (container, form, family or variant);
- separately typed evolutionary edges.

### Basal tension — §3.3.2, pp. 4–5, Figure 2
Straight cable; funicular cable; tied beam (beam-anchored and foundation-anchored, each with harp and fan arrangements); tied slab (radial and parallel ties); suspended cable (foundation- or strut-anchored); braced cable (single and double curvature); membrane (suspended between cables or stretched over a skeleton); tensioned band; rigid hanging sheet; pneumatic structure.

### Basal flexure — §3.3.3, pp. 5–6, Figure 3
Simple beam; Gerber beam; continuous beam; beam with tie; slab (simple, joisted and monolithic ribbed; unidirectional, bidirectional and principal-bending-line variants); portal frame (column-and-beam, Vierendeel and multi-bay); folded plate (prismatic, conical and polyhedral); post-tensioned slab; three-dimensional portal frame (multifaceted); hollow beam (box and tubular).

### Basal compression — §3.3.4, pp. 6–7, Figure 4
Column (with/without capital); arch (false, flat and curved; semicircular, segmental, pointed and variable-curvature); wall (flexible and rigid); flat vault; vault (barrel and ribbed); tied arch; serpentine wall; block; tree column; false dome; dome (smooth and ribbed); shell (geometric and non-geometric, with cylindrical, spherical, conical, hyperbolic-paraboloid, prismatic, pneumatic, hanging-form and free-form subtypes); tied vault (ribbed).

### Reticulated systems — §3.3.5, pp. 7–8, Figure 5
- Tension: planar and spatial cable trusses; net (synclastic and anticlastic); tensegrity (modular, including cable dome and bicycle-wheel types).
- Flexure: lattice frame, planar truss and space truss.
- Compression: curved truss, mesh and geodesic dome.

This is a transcription of the hierarchy as described in the article text and figure descriptions. It is not a claim that every listed node is a separate member of the authors' count of 83.

## 3. Important counting distinction

The paper reports 83 types derived from a broad literature synthesis. Its annex is a nested taxonomy that includes structural forms, families, subtypes and category containers. Therefore:
- 83 is stored as the **authors' reported inventory count**.
- The JSON's `nodes.length` is the count of transcribed taxonomy nodes.
- Form, family, variant and taxonomic-container counts are separately reported.
- These counts must not be equated until the authors' counting unit is reconstructed from the source literature and annex.

This avoids a false claim that a count of translated labels equals 83 independently defined structural types.

## 4. Evolutionary relationships

The JSON stores evolutionary links separately from taxonomy parentage. Examples explicitly shown or described include:
- Straight cable → tied beam → tied slab.
- Funicular cable → suspended cable → braced cable → membrane.
- Tensioned band → rigid hanging sheet.
- Simple beam → slab.
- Continuous beam → portal frame → folded plate.
- Multi-bay portal frame → three-dimensional portal frame.
- Column → wall; arch → vault.
- Planar truss → space truss.
- Planar cable truss → spatial cable truss.

The source explicitly states that the Gerber beam has no evident 2D or 3D successor and treats possible successors as open questions (§4, p. 9). Do not invent evolutionary edges to fill gaps.

## 5. Implications for USFO

The benchmark confirms that the first-pass audit's candidate gaps should be adjudicated against source hierarchy, not by string matching. Some important corrections:
- Column is a basal compression form, not merely an element.
- Gerber beam, continuous beam, tied beam, slab and portal frame are distinct source forms.
- Vierendeel beam/frame is not synonymous with a Vierendeel truss.
- A rigid hanging sheet is not a prestressed membrane.
- Cable-net, cable truss, spatial cable truss and membrane are different source concepts.
- Geodesic dome and general mesh are separate reticulated compression forms.
- A source taxonomy's evolutionary edge is not automatically an `is_a` or `part_of` relation.

USFO should retain its own stable form IDs and add mappings to source-node IDs. Do not replace USFO's 13 facets with this six-level taxonomy. The two systems classify different aspects and should be linked by a source crosswalk.

## 6. Limitations and remaining verification

1. The source claims at least 83 types; the article does not publish a flat machine-readable list of 83 independently counted records.
2. Annex 1 is an A3 diagram. The present transcription follows full-text descriptions and figure text; a visual review of the original annex is still required for every branch and arrow.
3. English labels are working translations; Spanish labels remain authoritative.
4. The taxonomy classifies predominant resistance and dimensional/evolutionary hierarchy. It does not cover all materials, geometries, construction processes, lifecycle states, analysis, uncertainty or verification semantics.
5. Source coverage is not proof of structural adequacy or regulatory compliance.

## 7. Reproducibility

Run:

```bash
python -m unittest tests.test_source_taxonomy_schanack_reyes_2026 -v
```

Primary source locators: §§3.2–3.3.5, pp. 4–8; §4, pp. 8–9; Annex 1, A3 taxonomy diagram.

## 8. First-pass USFO crosswalk

The JSON file now includes a `usfo_crosswalk` entry for every transcribed form, variant and family node. Match states are exact, partial or missing candidate. A partial match is never treated as equivalence; a missing candidate is not an automatic class-creation decision. The crosswalk preserves all 45 current USFO form IDs.

The first pass identifies foundational gaps including column, Gerber beam, beam with tie, slab, portal frame, post-tensioned slab, three-dimensional portal frame, serpentine wall, block, general mesh and curved truss. Several existing USFO records are related but too application-specific or narrow to cover the broader source terms.


## 8. Normalized crosswalk

The corrected source-to-USFO mapping is maintained in `data/schanack_reyes_2026_usfo_crosswalk.json`. It distinguishes exact matches, partial matches, missing form candidates, source taxonomy families and facet-level variants. Family and variant records are not incorrectly counted as missing standalone forms. The embedded `usfo_crosswalk` field in the JSON mirrors the corrected crosswalk records.

