# Definition-level literature triangulation

**Status:** targeted triangulation in progress; research draft. This audit does not certify the definitions or establish exhaustive literature coverage.

## Scope and method

All 45 records in `data/form_definitions.json` are mapped to their current bibliography entries. The companion `data/form_evidence_audit.json` records source-to-form relationships and separately tracks review of the operational definition, inclusion criteria and exclusion criteria.

Three evidence relationships are distinguished:

- **direct_topic** — the source explicitly addresses the named form or its defining mechanism. This is topical support, not automatic validation of every clause.
- **family_context** — the source supports a broader structural family or domain, but does not establish the individual form definition.
- **mechanics_context** — the source supports a general mechanics concept relevant to the form, not the full typology.

A claim is marked supported only after the relevant passage is inspected and its scope is matched to the exact clause. The current first pass deliberately leaves every clause as `not_yet_independently_verified`; source presence alone is not upgraded to evidence.

## New targeted sources added

- **Shell theory:** Gohnert, *Shell Structures: Theory and Design* (2021), covering cylindrical shells, circular domes, elliptical domes, hyperbolic shells and barrel vaults. Added as `SH-04` and linked to the five relevant forms.
- **Reciprocal frames:** Kohlhammer & Kotnik (2011), *Systemic Behaviour of Plane Reciprocal Frame Structures*, DOI 10.2749/101686611X12910257102596. Adds a structural-behaviour source for mutual support and member interaction; added as `RF-02`.
- **Deployable scissors:** Giménez Azorín, Santana & Berke (2024), *Computational investigation of bistable and non-bistable deployable scissor structures*, DOI 10.1016/j.istruc.2024.106063. Adds state and stability evidence; added as `DP-05`.
- **Extradosed bridges:** Collings & Gonzalez (2013), *Extradosed and cable-stayed bridges, exploring the boundaries*, DOI 10.1680/bren.10.00058. Important because the source explicitly treats the boundary between girder, extradosed and cable-stayed forms as non-sharp; added as `BR-06`.

## Findings and cautions

1. **Bridge definitions need subtype-specific evidence.** A general bridge engineering book can establish the broad family, but cannot be assumed to substantiate every distinction among box girder, cable-stayed, suspension, tied-arch, extradosed and movable bascule forms. The extradosed/cable-stayed boundary is explicitly transitional in the added source, so USFO should encode a boundary/overlap relation rather than force a false crisp distinction.
2. **Shell geometry and shell mechanics must be separated.** The added shell-theory source covers several geometric families, but the load response remains dependent on support, edge restraint, thickness, openings and loading. A geometric name alone must not imply membrane-only behaviour.
3. **Deployable form requires state-specific classification.** Scissor mechanisms should distinguish kinematic state, bistability/snap-through and load-bearing stability. A deployed configuration does not prove that the transition or unlocked state is stable.
4. **Reciprocal frames require member-interaction evidence.** Their defining feature is mutual support/interdependence, not merely a radial or visually interlaced timber layout.
5. **Bibliographic duplication exists.** The audit flags identical URLs registered under multiple IDs. IDs are retained for compatibility; future cleanup should designate canonical records and deprecate aliases without deleting historical identifiers.
6. **The current 45-form set is representative.** It is not an exhaustive enumeration of structural forms. Each record remains a research-draft class pending stronger clause-level evidence and domain review.

## Next evidence work

- Inspect primary passages for each definition, inclusion criterion and exclusion criterion, storing page/section locators and concise claim mappings.
- Add form-specific references for bridge subtypes, truss families, timber systems, geotechnical systems, pneumatic roofs and bio-inspired frames.
- Resolve duplicate bibliography identities through canonical-reference metadata while preserving existing IDs.
- Review ambiguous or continuous boundaries using explicit relations such as `overlaps_with`, `transitional_to` and context-qualified subclassing.
- Promote a clause from unverified only when its cited passage directly supports the stated scope; record contradictions and unresolved disagreements rather than smoothing them away.

## Research limitations

This is a targeted narrative triangulation, not a PRISMA systematic review. No universal structural-form ontology is established by the cited sources. The audit does not demonstrate novelty, completeness, engineering adequacy or code compliance.
