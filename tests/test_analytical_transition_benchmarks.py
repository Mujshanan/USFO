import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "examples" / "analytical_transition_benchmarks.py"
SPEC = importlib.util.spec_from_file_location("analytical_transition_benchmarks", MODULE_PATH)
BENCH = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BENCH)


class TestAnalyticalTransitionBenchmarks(unittest.TestCase):
    def test_beam_equilibrium_and_closed_form_response(self):
        r = BENCH.simply_supported_beam_central_point_load(12.0, 100_000.0, 200e9, 8e-4)
        self.assertAlmostEqual(r["left_vertical_reaction_n"] + r["right_vertical_reaction_n"], 100_000.0)
        self.assertAlmostEqual(r["maximum_bending_moment_nm"], 300_000.0)
        self.assertAlmostEqual(r["midspan_deflection_m"], 0.0225)

    def test_two_bar_truss_equilibrium_and_force_path(self):
        r = BENCH.symmetric_two_bar_truss_apex_load(12.0, 3.0, 100_000.0, 200e9, 0.01)
        self.assertAlmostEqual(2 * r["bar_axial_tension_n"] * (3.0 / r["bar_length_m"]), 100_000.0)
        self.assertAlmostEqual(r["left_horizontal_reaction_n"], 100_000.0)
        self.assertAlmostEqual(r["right_horizontal_reaction_n"], 100_000.0)

    def test_beam_to_truss_is_not_response_equivalent_in_example(self):
        beam = BENCH.simply_supported_beam_central_point_load(12.0, 100_000.0, 200e9, 8e-4)
        truss = BENCH.symmetric_two_bar_truss_apex_load(12.0, 3.0, 100_000.0, 200e9, 0.01)
        self.assertGreater(abs(beam["midspan_deflection_m"] - truss["apex_vertical_deflection_m"]), 1e-3)
        self.assertNotEqual(beam["horizontal_reaction_n"], truss["left_horizontal_reaction_n"])

    def test_arch_horizontal_thrust_equilibrium(self):
        r = BENCH.three_hinged_parabolic_arch_uniform_load(30.0, 6.0, 20_000.0)
        self.assertAlmostEqual(r["left_vertical_reaction_n"] + r["right_vertical_reaction_n"], 20_000.0 * 30.0)
        self.assertAlmostEqual(r["horizontal_thrust_n"], 375_000.0)
        self.assertAlmostEqual(r["left_horizontal_reaction_n"], r["right_horizontal_reaction_n"])

    def test_tie_closes_horizontal_thrust_in_idealization(self):
        arch = BENCH.three_hinged_parabolic_arch_uniform_load(30.0, 6.0, 20_000.0)
        tied = BENCH.three_hinged_tied_arch_uniform_load(30.0, 6.0, 20_000.0)
        self.assertAlmostEqual(tied["tie_tension_n"], arch["horizontal_thrust_n"])
        self.assertAlmostEqual(tied["left_horizontal_reaction_n"], 0.0)
        self.assertAlmostEqual(tied["right_horizontal_reaction_n"], 0.0)
        self.assertAlmostEqual(tied["left_vertical_reaction_n"], arch["left_vertical_reaction_n"])

    def test_machine_readable_record_matches_analytical_model(self):
        data = json.loads((ROOT / "data" / "analytical_transition_benchmarks.json").read_text())
        self.assertEqual(data["status"], "analytical-demonstrator-not-general-validation")
        self.assertEqual(len(data["models"]), 2)
        model = data["models"][0]
        c = model["context"]
        beam = BENCH.simply_supported_beam_central_point_load(
            c["span_m"], c["central_load_n"], c["youngs_modulus_pa"], c["beam_second_moment_m4"])
        truss = BENCH.symmetric_two_bar_truss_apex_load(
            c["span_m"], c["truss_rise_m"], c["central_load_n"],
            c["youngs_modulus_pa"], c["truss_bar_area_m2"])
        self.assertAlmostEqual(beam["midspan_deflection_m"], model["beam_results"]["midspan_deflection_m"])
        self.assertAlmostEqual(truss["apex_vertical_deflection_m"], model["truss_results"]["apex_vertical_deflection_m"])
        self.assertEqual(model["preservation_assessment"], "MP-0; no preservation demonstrated")
        self.assertEqual(data["models"][1]["preservation_assessment"],
                         "MP-0; equilibrium identities checked for the stated idealization only")

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            BENCH.simply_supported_beam_central_point_load(0, 1, 1, 1)


if __name__ == "__main__":
    unittest.main()
