# Mechanically Derived, Set-Valued Load-Transfer Corridors

**Research ID:** USFO-MECHANICAL-CORRIDORS-001  
**Version:** 0.1.0  
**Status:** proposed framework; conditional mathematical results stated below; no implementation or structural benchmark claimed.  
**Research date:** 2026-12-25

## 1. Objective

Define physical load-transfer corridors from the declared mechanics of a structural system, rather than from analyst-drawn routes, mesh-cell adjacency, or an arbitrary graph traversal. The output is set-valued: multiple corridors may be mechanically indistinguishable, and the method must not force a unique winner where the mechanics do not identify one.

A corridor is not automatically a load path. The framework distinguishes:

1. the mechanical state and transfer field;
2. a physical region extracted from a declared observable;
3. evidence that the region actually transfers load between declared source and destination regions;
4. a path decomposition, which may be non-unique.

## 2. Equilibrium field and transfer observables

For a continuum body,
\[
\nabla\cdot\sigma+b=0\quad\text{in }\Omega,
\]
with Cauchy stress \(\sigma\), body-force density \(b\), and displacement \(u\). A cut \(\Gamma\) with normal \(n\) carries traction \(t=\sigma n\). Its resultant wrench about \(x_0\) is
\[
\mathcal W(\Gamma)=
\begin{bmatrix}
\int_\Gamma\sigma n\,dA\\
\int_\Gamma(x-x_0)\times(\sigma n)\,dA
\end{bmatrix}.
\]

The full traction field should be retained where resultants can conceal local cancellation. For a region bounded by cuts, the divergence theorem gives force and moment balance including body forces and side-boundary tractions. A cut-transfer measurement is therefore mechanically grounded, but it does not by itself define a unique route.

Do not identify stress magnitude, strain-energy density, principal stress trajectories, or sensitivity with load flow:
- stress magnitude is an intensity indicator;
- elastic energy density measures stored energy;
- principal stress directions are local eigendirections;
- sensitivity measures response to parameter perturbations;
- cut traction/resultants measure transfer across a specified interface.

These observables answer different questions and must remain separately typed.

## 3. Conservation does not identify a unique flux

For a scalar flux model \(\nabla\cdot j=f\), if \(k\) is divergence-free and has zero normal boundary flux, then \(j+k\) satisfies the same conservation equation and boundary flux data. Thus source, destination and conservation alone do not identify a unique flux field or path decomposition.

The analogous finite-network statement is that if nodal equilibrium is \(Bq=f\), then \(q+z\) also satisfies equilibrium for any cycle-space vector \(z\in\ker B\), provided the admissibility constraints permit it. Constitutive laws and a solved mechanical state may select the physical member forces, but decomposition of a given transfer field into source-to-destination paths can still be non-unique.

**Theorem C1 — Conservation non-identifiability.** If \(j\) satisfies \(\nabla\cdot j=f\), and nonzero \(k\) satisfies \(\nabla\cdot k=0\) and \(k\cdot n=0\) on the boundary, then \(j\) and \(j+k\) satisfy the same conservation equation and boundary flux. Proof is linearity.

## 4. No universal unique corridor selector

Suppose a structural system has an automorphism \(\tau\) that exchanges two distinct, mechanically equivalent corridors \(P_1,P_2\). A deterministic, symmetry-equivariant selector must return a corridor fixed by \(\tau\). Neither singleton is fixed. Therefore no such selector can choose exactly one corridor.

**Theorem C2 — Symmetry obstruction.** If a structure is invariant under an automorphism exchanging two candidate corridors, a symmetry-equivariant rule cannot select exactly one of them. The correct result is the set \(\{P_1,P_2\}\), or a larger equivalence class if appropriate.

This is not a failure of the method. It is an identifiability limit that should be represented explicitly.

## 5. Candidate physical corridor construction

Given a declared equilibrium solution and a mechanically meaningful scalar indicator \(g\), define the superlevel filtration
\[
P_c(g)=\{x\in\Omega:g(x)\ge c\},\qquad c\in\mathbb R.
\]
Track connected components over thresholds rather than selecting one arbitrary threshold. For tame fields on a suitable compact domain, persistence diagrams satisfy
\[
d_B(D(g),D(g_h))\le\|g-g_h\|_{L^\infty}.
\]
This can identify robust connected features under bounded field perturbations. It does **not** prove that a persistent component is a load path.

Possible indicators include stress intensity and elastic-energy density, but neither is a universal transfer flux. Any use must declare its physical meaning, units, normalization, source/destination context and validity domain.

A candidate corridor \(P\) must at least:
- be a physical subset of \(\Omega\), not a set of mesh-cell IDs;
- connect declared source and destination regions;
- persist under a declared field-error model;
- have mechanically relevant traction/transfer evidence across admissible cuts;
- retain all tied or symmetry-equivalent candidates.

A cut certificate may require a lower bound on a declared transfer norm over a declared cut family. Resultant-only tests are insufficient when local opposing tractions can cancel. The exact test is system- and observable-dependent; no universal scalar threshold is asserted.

## 6. Singularities and approximation

The superlevel-set geometry result requires regularity and transversality assumptions near the threshold. At stress singularities, point loads, re-entrant corners, or other unbounded-field locations, an \(L^\infty\) field-error estimate may fail. In such regions:
- exclude a declared singular neighborhood only if the physical claim is explicitly restricted;
- otherwise use fixed physical corridors and certified \(L^1\) field-error bounds for integral scores where available;
- do not infer corridor-shape stability from \(L^1\) convergence alone;
- return ABSTAIN if the required geometric or transfer evidence cannot be certified.

## 7. Transformation compatibility

Let \(T:S_A\to S_B\) be a structural transformation, with equilibrium-state correspondence \(H\). Corridor covariance is a target theorem, not an assumption:
\[
\mathfrak P^\star(S_B,c_B)
=
T_{\mathfrak P}[\mathfrak P^\star(S_A,c_A)].
\]
It requires compatible source/destination mappings, transfer-field transformation laws, observable covariance, topology/connectedness control, and approximation-error bounds. Equilibrium correspondence alone is insufficient: an observable can change under the same state map.

Where topology changes, corridor mapping may be one-to-many or many-to-many. Where transfer decompositions are non-unique, preserve the admissible decomposition set rather than selecting one without justification.

## 8. Three separate corridor scores

\[
I_{\rm transfer}(P):\text{ transfer across declared cuts},
\]
\[
I_{\rm energy}(P):\text{ stored elastic energy in }P,
\]
\[
I_{\rm sensitivity}(P):\text{ response sensitivity associated with }P.
\]

Do not combine these into one score without a declared decision objective and dimensional normalization. Transfer should be the primary observable for a load-transfer claim; energy and sensitivity are complementary analyses.

## 9. Fail-closed outputs

- **CERTIFIED_SET:** corridor set, transfer evidence, field/error bounds, and ranking/tie status all certified within scope.
- **SWITCH_OR_TIE:** ranking changes or multiple corridors remain equivalent.
- **ABSTAIN:** singularity, incomplete source/destination coverage, non-unique decomposition without a set-valued result, missing transformation law, or insufficient error bound.
- **REFUTED:** a verified counterexample violates a stated corridor or transformation claim.

A corridor certificate does not establish structural safety, code compliance, or global optimality. Authoritative analysis and code verification remain separate.

## 10. Novelty boundary and literature

Load-path identification is not new. Relevant prior work includes:
- Kelly & Elsley (1995), “A procedure for determining load paths in elastic continua,” *Engineering Computations*, DOI: https://doi.org/10.1108/02644409510799721.
- Kelly & Tosh (2000), “Interpreting load paths and stress trajectories in elasticity,” *Engineering Computations*, DOI: https://doi.org/10.1108/02644400010313084.
- Marhadi & Venkataraman (2009), “Comparison of Quantitative and Qualitative Information Provided by Different Structural Load Path Definitions,” DOI: https://doi.org/10.1051/ijsmdo/2009014. The paper reports multiple methods and no single accepted universal approach.
- Kelly et al. (2011), “On interpreting load paths and identifying a load bearing topology from finite element analysis,” *Finite Elements in Analysis and Design*, DOI: https://doi.org/10.1016/j.finel.2011.03.007.
- Tamijani, Hurley & Gharibi (2018), “Determination of load paths in plates and shells,” *Thin-Walled Structures*, DOI: https://doi.org/10.1016/j.tws.2018.02.031; uses a load-function method and Helmholtz decomposition of stress resultants.
- Zhao, Xiao & Wu (2025), “Load Path Analysis for Structural Design and Optimization: A Brief Review,” DOI: https://doi.org/10.22055/jacm.2025.48402.5207; reviews stress- and stiffness-based methods.

Accordingly, novelty must **not** be claimed for load-path visualization, stress trajectories, energy localization, persistence stability as a mathematical result, or non-uniqueness in isolation.

**Potential USFO contribution (unverified):** an integrated, mechanically typed and transformation-aware corridor-identification contract that (i) distinguishes state fields, transfer observables, physical corridors and path decompositions; (ii) returns set-valued corridors under symmetry/non-identifiability; (iii) combines cut-transfer evidence with approximation/persistence bounds; (iv) transports corridor sets across typed structural transformations; and (v) fails closed when singularities, unmatched routes or incomplete correspondence prevent certification.

This is a synthesis hypothesis. A systematic comparison against the cited load-path methods, stress-function/Helmholtz methods, topology optimization, persistent topology, and structural transformation verification is still required before any first-of-kind claim.

## 11. Proof and validation obligations

1. Specify transfer observable(s) for trusses, beams/frames, plates/shells and 3D continua.
2. Prove cut-balance identities including body forces and side-boundary terms.
3. Characterize admissible nullspaces and decomposition non-uniqueness.
4. Define a physically justified corridor indicator or set-valued construction.
5. Prove stability under the actual field approximation norm; handle singular sets separately.
6. Prove transformation covariance under explicit field and observable laws.
7. Benchmark mesh refinement, coordinate changes, symmetric twin paths, branch switching, singular fields, and topology changes.
8. Compare against Kelly-style stress-vector paths, stress-function/Helmholtz methods, stiffness-based methods, and topology-optimization baselines.

No implementation, independent solver validation, FE benchmark, or Lean proof is claimed by this document.
