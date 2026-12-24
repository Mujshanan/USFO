# Analytical transition benchmarks

## Status

These are transparent, closed-form **analytical demonstrators**, not finite-element validation, experiments, or proof of general mechanical equivalence. They instantiate two candidate edges from the connectivity graph under tightly declared assumptions. Both remain MP-0 in the graph.

## 1. Beam versus two-bar truss

A simply supported Euler–Bernoulli beam of span 12 m carries a 100 kN midspan point load. It is compared with a symmetric two-bar pin-jointed triangular truss of the same span and 3 m rise, carrying the load at its apex. Both use E = 200 GPa; beam I = 8e-4 m⁴ and truss bar area A = 0.01 m².

For the beam:

- Reactions: 50 kN each.
- Maximum bending moment: 300 kN·m.
- Midspan deflection: 22.5 mm.
- Horizontal reaction: zero.

For the truss:

- Each bar length: approximately 6.708 m.
- Each bar tension: approximately 111.803 kN.
- Horizontal support reaction magnitude: 100 kN at each support.
- Apex vertical deflection: approximately 0.839 mm.

Both satisfy their own idealized equilibrium equations, but their force paths, horizontal reactions and vertical displacements differ. The example demonstrates why a beam-to-truss transition cannot be presumed mechanically preserving. It does not prove that no specially designed or calibrated truss can approximate a beam over a restricted response domain.

## 2. Arch versus tied arch

A three-hinged parabolic arch of 30 m span and 6 m rise carries a full-span uniform vertical load of 20 kN/m. The tied version uses an ideal axial tie closing the horizontal thrust.

For the untied arch:

- Vertical reactions: 300 kN each.
- Horizontal thrust/reactions: 375 kN.

For the tied arch:

- Vertical reactions: 300 kN each.
- Ideal external horizontal reactions: zero.
- Tie tension: 375 kN.

Under these assumptions, the tie replaces external horizontal thrust reactions with an internal tensile force path. This is an equilibrium relationship for the stated idealization, not equivalence of the complete structural systems.

## 3. Reproducibility

The pure-Python functions are in `examples/analytical_transition_benchmarks.py`; machine-readable inputs, results and limitations are in `data/analytical_transition_benchmarks.json`. Tests independently recompute the stated identities and compare the two model responses.

Run:

```bash
python -m unittest discover -s tests -v
```

## 4. What this does and does not establish

- It checks selected closed-form equilibrium and response expressions.
- It provides reproducible, context-bound counterexamples to assuming generic mechanical equivalence.
- It does not validate either candidate edge at MP-2 or above.
- It does not cover stability, buckling, nonlinear response, construction stages, imperfections, connection behaviour or material failure.
- The connectivity graph must retain zero validated edges until stronger evidence and independent review are available.

## 5. Next validation step

Build independent numerical models for the same frozen contexts, then expand load cases and boundary conditions. For the beam/truss pair, compare displacements and energy as well as reactions and member forces. For the arch/tied-arch pair, add tie and arch compatibility, connection stiffness, second-order effects and stability. Only then consider an MP-2 claim, and only within a stated validity domain.
