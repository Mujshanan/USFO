import sys
import unittest
from fractions import Fraction
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
from fixed_length_c4_context_family import (classify_linkage_context, circle_intersection_discriminant,
    combined_context_events, geometric_transition_contexts, mechanical_modal_equilibria, rank_transition_contexts)

class TestFixedLengthC4ContextFamily(unittest.TestCase):
    def test_generic_side_below_two_has_two_circle_components(self):
        r = classify_linkage_context(Fraction(3, 2))
        self.assertEqual(r["fiber_type"], "two_disjoint_circles")
        self.assertEqual((r["connected_components"], r["betti_1"]), (2, 2))
        self.assertFalse(r["rigidity_rank_drop"])
    def test_aligned_boundary_is_bouquet_of_two_circles(self):
        r = classify_linkage_context(Fraction(2))
        self.assertEqual(r["fiber_type"], "two_circles_meeting_at_one_toggle")
        self.assertEqual((r["connected_components"], r["betti_1"]), (1, 2))
        self.assertEqual(r["collinear_configurations"], 1)
        self.assertTrue(r["rigidity_rank_drop"])
    def test_generic_side_above_two_has_one_circle(self):
        r = classify_linkage_context(Fraction(5, 2))
        self.assertEqual(r["fiber_type"], "one_circle")
        self.assertEqual((r["connected_components"], r["betti_1"]), (1, 1))
        self.assertFalse(r["rigidity_rank_drop"])
    def test_exact_circle_intersection_threshold(self):
        lo = circle_intersection_discriminant(Fraction(3, 2), -1)
        at = circle_intersection_discriminant(Fraction(2), -1)
        hi = circle_intersection_discriminant(Fraction(5, 2), -1)
        self.assertGreater(lo["intersection_height_squared"], 0)
        self.assertEqual(at["intersection_height_squared"], 0)
        self.assertLess(hi["intersection_height_squared"], 0)
    def test_rank_and_topology_are_separately_registered(self):
        self.assertEqual(rank_transition_contexts(), (Fraction(2),))
        self.assertEqual(geometric_transition_contexts(), (Fraction(2),))
    def test_mechanical_pitchfork_branches(self):
        lo, at, hi = (mechanical_modal_equilibria(x) for x in (Fraction(1,2), Fraction(1), Fraction(3,2)))
        self.assertEqual(lo["central_branch"]["stability"], "stable")
        self.assertEqual(at["central_branch"]["stability"], "degenerate")
        self.assertEqual(hi["central_branch"]["stability"], "unstable")
        self.assertEqual(len(hi["side_branches"]), 2)
        self.assertTrue(all(s["stability"] == "stable" for s in hi["side_branches"]))
    def test_geometric_and_mechanical_transition_loci_are_distinct(self):
        g = combined_context_events(2, Fraction(1,2))
        m = combined_context_events(Fraction(3,2), 1)
        both = combined_context_events(2, 1)
        self.assertTrue(g["delta_top"]); self.assertFalse(g["delta_stability"])
        self.assertFalse(m["delta_top"]); self.assertTrue(m["delta_stability"])
        self.assertTrue(both["delta_top"]); self.assertTrue(both["delta_stability"])
    def test_context_domains_are_enforced(self):
        with self.assertRaises(ValueError): classify_linkage_context(3)
        with self.assertRaises(ValueError): mechanical_modal_equilibria(2)

if __name__ == "__main__":
    unittest.main()
