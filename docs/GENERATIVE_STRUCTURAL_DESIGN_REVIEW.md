# Generative structural design: practice and research evidence map

USFO v0.5.0 · Review date: 2026-12-24

## Purpose

This review compares documented computational-design practices and topology-generation research. It is an evidence map, not a ranking of firms. The machine-readable records are in [`data/practice_cases.json`](../data/practice_cases.json).

The comparison deliberately separates three workflows:

1. **Generative design** explores alternatives against parameters, constraints, preferences and performance criteria.
2. **Structural topology optimization** changes material distribution or connectivity within a defined design domain under stated mechanical objectives and constraints.
3. **AI-assisted generation** predicts, proposes or accelerates alternatives. Its outputs remain candidates until independently analysed and verified.

These are related but non-equivalent. A parametric model is not automatically a topology optimizer; a topology-optimized component is not automatically a complete structural system; and an AI prediction is not a structural certificate.

## Comparative evidence

| Organization / group | Documented workflow | Structural topology optimization? | Evidence level | What the evidence establishes |
|---|---|---:|---|---|
| Arup — InForm | Constraint- and preference-driven generative exploration | Not established for InForm itself | B — practice/tool capability | Official platform description reports generation and comparison of thousands of workable alternatives. |
| SOM — Los Angeles courthouse | Topology optimization followed by steel section optimization | Yes | A — named project workflow | Vendor case study reports a two-stage structural workflow and 10% lower steel requirement with improved global performance. |
| ZHA — ZHCODE | AI-assisted prediction of topology patterns for early design | Yes, as source method/training target | C — early prototype | 2024 presentation reports preliminary chair-example prediction performance; not a verified building-scale deployment. |
| Foster + Partners — Applied R+D / Specialist Modelling Group | Parametric geometry, building physics, fabrication strategy and cross-disciplinary R+D | Not established by cited sources | D — context only | Official pages document computational and fabrication research capabilities, not a specific topology-optimized building. |
| RMIT — Intelligent Forms | BESO form-finding integrated with robotic additive manufacturing and printed formwork | Yes | A — fabricated demonstrators | Institutional project page documents fabricated pavilions and an installation wall. |

Evidence levels describe the strength and scope of the cited documentation, not the overall quality of an organization. See the JSON records for exact claims, caveats and source URLs.

## Findings

### 1. Different kinds of generative capability

Arup's InForm illustrates multi-criteria option exploration: parametric designs, client preferences and constraints are combined to support rapid comparison. This is valuable upstream of structural design, but the platform description does not identify InForm as a topology-optimization solver.

SOM's courthouse case is a more direct structural optimization example. The reported sequence first uses topology optimization to find a load path and then optimizes steel sections. This is an important bridge between continuum material-distribution optimization and a realizable member-based structural system.

ZHA's presentation describes a different role for AI: learning a rapid approximation of topology-optimization outputs from local geometric features. The stated objective is to guide early exploration, not to replace finite-element analysis. The preliminary accuracy figures should not be generalized beyond the example without the dataset, validation protocol and independent reproduction.

Foster + Partners documents a mature computational design and fabrication research ecosystem. The available sources establish the practice's capabilities in geometry, building physics, robotics and additive manufacturing, but do not justify assigning it a building-scale topology-optimization case in this dataset.

RMIT's Intelligent Forms project provides a valuable physical-demonstrator reference: BESO-derived forms were connected to robotic printing and fabrication workflows. It demonstrates that topology-driven geometry can reach physical prototypes, while leaving the distinction between demonstrator and code-certified building explicit.

### 2. Research landscape

The 2024 systematic mapping study by Izumi and colleagues reports a screened corpus of 152 articles from 2014–2023. It finds a substantial architectural optimization literature but also points to gaps in the application of topology optimization to architectural projects and spatial structural systems. The study is a useful map of published research; it should not be interpreted as a count of built, independently verified projects.

## Cross-case conclusions

- **The design domain matters.** Many topology-optimization workflows begin with a prescribed envelope, support condition and loading model. They optimize within that problem rather than discovering every possible structural concept.
- **A load path is not yet a structural system.** Converting a density field or organic continuum into members, joints, connections, supports, erection stages and tolerances is a separate synthesis problem.
- **Geometry and topology must remain distinct.** Similar surfaces can encode different connectivity and force paths; the same topology can have different performance under changed geometry, material, connections or boundary conditions.
- **Fabrication evidence is not verification evidence.** A printed or assembled demonstrator establishes physical feasibility at a particular scale and configuration, not code compliance, durability or certification.
- **AI should be treated as a proposal mechanism.** Surrogate predictions can accelerate exploration, but uncertainty, out-of-distribution detection and solver-based verification remain necessary.
- **Evidence provenance should travel with the design.** The input domain, loads, supports, material assumptions, algorithm, parameters, geometry conversion, analysis results and verification decisions should be traceable.

## Research opportunities for USFO

These are candidate research directions derived from the comparison, not claims of proven novelty.

### Opportunity 1 — Context-conditioned structural system generation

Generate candidate structural concepts conditioned on function, span, load cases, supports, material, construction constraints and performance targets. The generator should be able to select or combine mechanics families rather than merely deform a preselected geometry.

**Research question:** Can a generator choose and justify both a structural family and its topology under a declared context, while preserving interpretable force-transfer mechanisms?

### Opportunity 2 — Topology-to-constructible-system synthesis

Create an explicit transformation from continuum or graph-based optimization output to a member/surface system with joints, connection zones, tolerances, fabrication constraints and assembly logic.

**Research question:** Which structural invariants and performance bounds can be preserved during topology-to-system conversion, and how can their loss be measured?

### Opportunity 3 — Multi-scale and multi-physics continuity

Connect global structural topology to local section or material architecture, including anisotropy, graded lattices, manufacturing limits and scale-dependent constitutive response.

**Research question:** Under what assumptions can local homogenized behaviour remain valid as the global design evolves or the scale separation breaks down?

### Opportunity 4 — Verified AI-assisted generation

Use learned models to propose candidates or approximate expensive searches, but couple them to uncertainty estimates, independent mechanics solvers, constraint checking and counterexample-guided refinement.

**Research question:** Can the system reject unsafe or unsupported AI proposals and return a traceable verification record for each accepted candidate?

### Opportunity 5 — Design and certificate continuity

Represent the lineage from requirements and context through concept, topology, geometry, discretization, analysis, fabrication and verification. When any assumption changes, determine which prior results remain valid and which must be recomputed.

**Research question:** Can validity of a prior certificate be maintained under bounded design changes, or can the system identify the precise change that invalidates it?

## Recommended USFO architecture

Keep the following as separate linked entities:

1. **Structural concept** — selected system family and mechanics intent.
2. **Structural topology** — connectivity or material-distribution structure.
3. **Geometric realization** — dimensions, curves, surfaces and spatial embedding.
4. **Constructible realization** — members, joints, interfaces, tolerances and assembly.
5. **Analysis state** — loads, supports, materials, idealizations and solver model.
6. **Verification record** — checks, assumptions, results, uncertainty and certificate status.
7. **Generation provenance** — algorithm, version, parameters, seeds, constraints and transformations.

This separation extends the existing six-dimension structural model without collapsing generation method into structural type.

## Limits and next validation

The current case set is intentionally small and source-limited. Vendor and practice pages are useful primary evidence for their own workflows but are not independent performance audits. The next research pass should add peer-reviewed project evaluations, published structural drawings or technical reports where available, and independent comparisons of predicted versus analysed and as-built performance. No claim of novelty should be made until a focused prior-art search is completed.
