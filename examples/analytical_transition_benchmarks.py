"""Transparent closed-form statics benchmarks for selected USFO transitions.

These are idealized analytical checks, not finite-element analyses or validation
of general mechanical equivalence. SI units are used throughout.
"""
from math import hypot


def simply_supported_beam_central_point_load(span_m, load_n, youngs_modulus_pa, second_moment_m4):
    """Euler-Bernoulli, prismatic, linear-elastic beam; small deflection."""
    if min(span_m, load_n, youngs_modulus_pa, second_moment_m4) <= 0:
        raise ValueError("All inputs must be positive.")
    return {
        "left_vertical_reaction_n": load_n / 2.0,
        "right_vertical_reaction_n": load_n / 2.0,
        "maximum_bending_moment_nm": load_n * span_m / 4.0,
        "midspan_deflection_m": load_n * span_m**3 / (48.0 * youngs_modulus_pa * second_moment_m4),
        "horizontal_reaction_n": 0.0,
    }


def symmetric_two_bar_truss_apex_load(span_m, rise_m, load_n, youngs_modulus_pa, area_m2):
    """Pin-jointed two-bar triangular truss with a vertical apex load."""
    if min(span_m, rise_m, load_n, youngs_modulus_pa, area_m2) <= 0:
        raise ValueError("All inputs must be positive.")
    half_span = span_m / 2.0
    bar_length = hypot(half_span, rise_m)
    sin_theta = rise_m / bar_length
    cos_theta = half_span / bar_length
    axial_force = load_n / (2.0 * sin_theta)
    vertical_deflection = load_n * bar_length / (2.0 * youngs_modulus_pa * area_m2 * sin_theta**2)
    horizontal_reaction = axial_force * cos_theta
    return {
        "left_vertical_reaction_n": load_n / 2.0,
        "right_vertical_reaction_n": load_n / 2.0,
        "bar_length_m": bar_length,
        "bar_axial_tension_n": axial_force,
        "left_horizontal_reaction_n": horizontal_reaction,
        "right_horizontal_reaction_n": horizontal_reaction,
        "apex_vertical_deflection_m": vertical_deflection,
    }


def three_hinged_parabolic_arch_uniform_load(span_m, rise_m, load_per_m_n):
    """Three-hinged parabolic arch under full-span uniform vertical load."""
    if min(span_m, rise_m, load_per_m_n) <= 0:
        raise ValueError("All inputs must be positive.")
    vertical_reaction = load_per_m_n * span_m / 2.0
    horizontal_thrust = load_per_m_n * span_m**2 / (8.0 * rise_m)
    return {
        "left_vertical_reaction_n": vertical_reaction,
        "right_vertical_reaction_n": vertical_reaction,
        "left_horizontal_reaction_n": horizontal_thrust,
        "right_horizontal_reaction_n": horizontal_thrust,
        "crown_moment_nm": 0.0,
        "horizontal_thrust_n": horizontal_thrust,
    }


def three_hinged_tied_arch_uniform_load(span_m, rise_m, load_per_m_n):
    """Same ideal arch with a tie that closes horizontal thrust internally."""
    arch = three_hinged_parabolic_arch_uniform_load(span_m, rise_m, load_per_m_n)
    return {
        "left_vertical_reaction_n": arch["left_vertical_reaction_n"],
        "right_vertical_reaction_n": arch["right_vertical_reaction_n"],
        "left_horizontal_reaction_n": 0.0,
        "right_horizontal_reaction_n": 0.0,
        "tie_tension_n": arch["horizontal_thrust_n"],
        "arch_horizontal_thrust_n": arch["horizontal_thrust_n"],
    }
