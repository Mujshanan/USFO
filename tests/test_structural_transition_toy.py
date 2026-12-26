import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

from structural_transition_toy import evaluate_context, exact_transition_sets


class TestStructuralTransitionToy(unittest.TestCase):
    def test_exact_fiber_types_on_hardt_cells(self):
        self.assertEqual(evaluate_context(Fraction(-1, 2))["fiber_cardinality"], 0)
        self.assertEqual(evaluate_context(Fraction(0))["fiber_cardinality"], 1)
        self.assertEqual(evaluate_context(Fraction(1, 2))["fiber_cardinality"], 2)

    def test_equilibrium_branch_is_regular_everywhere(self):
        for c in (Fraction(-3, 2), Fraction(-1), Fraction(0),
                  Fraction(1), Fraction(3, 2)):
            result = evaluate_context(c)
            self.assertEqual(result["equilibrium"], c)
            self.assertEqual(result["equilibrium_jacobian"], Fraction(1))

    def test_topological_and_mechanical_events_are_distinct(self):
        events = exact_transition_sets()
        self.assertEqual(events["delta_top"], (Fraction(0),))
        self.assertEqual(events["delta_equilibrium"], ())
        self.assertEqual(events["delta_stability"], (Fraction(-1), Fraction(1)))
        self.assertEqual(events["delta_active"], (Fraction(-1),))
        self.assertEqual(events["delta_failure"], (Fraction(1),))
        self.assertNotEqual(events["delta_top"], events["delta_stability"])

    def test_inertia_changes_only_at_tangent_singularities(self):
        self.assertEqual(evaluate_context(Fraction(-3, 2))["tangent_inertia"], "negative")
        self.assertEqual(evaluate_context(Fraction(-1))["tangent_inertia"], "singular")
        self.assertEqual(evaluate_context(Fraction(0))["tangent_inertia"], "positive")
        self.assertEqual(evaluate_context(Fraction(1))["tangent_inertia"], "singular")
        self.assertEqual(evaluate_context(Fraction(3, 2))["tangent_inertia"], "negative")

    def test_declared_active_and_failure_signs(self):
        self.assertEqual(evaluate_context(Fraction(-1))["active_sign"], "zero")
        self.assertEqual(evaluate_context(Fraction(1))["limit_state_sign"], "zero")
        self.assertEqual(evaluate_context(Fraction(0))["active_sign"], "positive")
        self.assertEqual(evaluate_context(Fraction(0))["limit_state_sign"], "negative")

    def test_context_domain_is_enforced(self):
        with self.assertRaises(ValueError):
            evaluate_context(Fraction(2))


if __name__ == "__main__":
    unittest.main()
