# Crosswalk correction and count reconciliation

The first source-to-USFO mapping was intentionally conservative but counted every family node as a missing standalone form. That is not a valid interpretation of the source taxonomy. Use `data/schanack_reyes_2026_usfo_crosswalk.json` as the authoritative first-pass crosswalk.

The corrected crosswalk separates:
- 41 source family groupings;
- 23 source facet-level variants;
- 41 source form-level nodes;
- exact, partial and missing-candidate mappings for form-level nodes.

It contains 105 records across forms, variants and families. The article reports **at least 83** literature-derived structural types, but does not publish a flat 83-row machine-readable inventory. Therefore the exact count reconciliation remains open. Do not describe the 105 crosswalk terms as 105 structural types or the 20 missing-candidate form nodes as 20 confirmed new structural forms.

The 20 missing-candidate form-level nodes are review candidates, not automatic new classes. Some subtype distinctions should be encoded in existing USFO facets. Preserve current USFO IDs until the full definitions and source evidence have been reviewed.
