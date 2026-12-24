# Schanack–Reyes 2026: normalized source-to-USFO crosswalk

This report supersedes the initial crosswalk embedded in the source transcription dataset where family nodes were incorrectly counted as missing standalone form candidates.

## Coverage

- Source paper reports **at least 83** structural types from its literature synthesis.
- Transcribed hierarchy: 129 nodes (64 form/variant nodes, 41 family nodes, 24 hierarchy/container nodes).
- Crosswalk records: 105 form, variant and family terms.
- The paper does not publish a flat machine-readable list identifying exactly which 83 labels are counted as independent structural types. Therefore the exact 83-row reconciliation remains open.

## Match semantics

| Status | Meaning |
|---|---|
| exact | Same structural form at current USFO granularity |
| partial | Related or narrower/broader USFO form exists |
| missing_candidate | No distinct USFO form record found; requires review |
| taxonomy_family | Source family grouping, not a separate form |
| facet_level_variant | Subtype/variant; may belong in a USFO facet rather than a new form |

## Important missing-form candidates

The first-pass form-level review identifies:
- Column
- Gerber beam
- Beam with tie
- Slab
- Portal frame
- Post-tensioned slab
- Three-dimensional portal frame
- Serpentine wall
- Massive compression block
- Reticulated mesh
- Curved compression truss
- Spatial cable truss
- Rigid hanging sheet

Several current records are only partial matches: for example, a bridge-scale tied arch does not fully represent a generic tied arch; a box-girder bridge does not fully represent all hollow beams; and a Vierendeel truss is not identical to a Vierendeel frame/beam.

Family and variant labels are not counted as missing form classes. Many such distinctions should be encoded in GEO, TOP, CON or SYS rather than by proliferating form IDs.

## Reconciliation still required

The source reports at least 83 types but does not publish a flat 83-row machine-readable inventory. The article's hierarchy contains forms, families and variants. This crosswalk preserves those levels and refuses to manufacture an exact 83-record list by counting all labels indiscriminately.

To complete the exact count reconciliation, the remaining research must trace the article's 83 literature-derived type units to their cited source passages and decide whether each source unit is a distinct form, subtype, family or alias.

The detailed machine-readable crosswalk is `data/schanack_reyes_2026_usfo_crosswalk.json`.
