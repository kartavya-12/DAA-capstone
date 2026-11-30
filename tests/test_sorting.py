"""
Unit tests for Module 1: Merge Sort Parcel Prioritization
Covers: Normal cases, empty list, single element, equal priorities, equal deadlines, reverse order.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from algorithms.merge_sort import merge_sort_parcels, compare_parcels


class TestMergeSort(unittest.TestCase):

    def test_empty_list(self):
        sorted_p, trace = merge_sort_parcels([])
        self.assertEqual(sorted_p, [])
        self.assertEqual(trace, [])

    def test_single_element(self):
        p = [{"parcel_id": "P01", "priority": 3, "deadline": 14}]
        sorted_p, _ = merge_sort_parcels(p)
        self.assertEqual(len(sorted_p), 1)
        self.assertEqual(sorted_p[0]["parcel_id"], "P01")

    def test_priority_ordering(self):
        # Higher priority must come first
        parcels = [
            {"parcel_id": "P1", "priority": 1, "deadline": 10},
            {"parcel_id": "P2", "priority": 5, "deadline": 18},
            {"parcel_id": "P3", "priority": 3, "deadline": 12}
        ]
        sorted_p, _ = merge_sort_parcels(parcels)
        self.assertEqual([p["parcel_id"] for p in sorted_p], ["P2", "P3", "P1"])

    def test_equal_priority_earlier_deadline_first(self):
        # If priorities are equal, earlier deadline must come first
        parcels = [
            {"parcel_id": "P_Late", "priority": 4, "deadline": 18},
            {"parcel_id": "P_Early", "priority": 4, "deadline": 10},
            {"parcel_id": "P_Mid", "priority": 4, "deadline": 14}
        ]
        sorted_p, _ = merge_sort_parcels(parcels)
        self.assertEqual([p["parcel_id"] for p in sorted_p], ["P_Early", "P_Mid", "P_Late"])

    def test_duplicate_priority_and_deadline_stability(self):
        parcels = [
            {"parcel_id": "P_A", "priority": 3, "deadline": 12},
            {"parcel_id": "P_B", "priority": 3, "deadline": 12}
        ]
        sorted_p, _ = merge_sort_parcels(parcels)
        self.assertEqual(len(sorted_p), 2)
        # Deterministic order preserved
        self.assertEqual(sorted_p[0]["parcel_id"], "P_A")
        self.assertEqual(sorted_p[1]["parcel_id"], "P_B")

    def test_reverse_sorted_input(self):
        parcels = [
            {"parcel_id": f"P{i}", "priority": i, "deadline": 20 - i}
            for i in range(1, 10)
        ]
        sorted_p, _ = merge_sort_parcels(parcels)
        # First should have highest priority (9)
        self.assertEqual(sorted_p[0]["priority"], 9)
        self.assertEqual(sorted_p[-1]["priority"], 1)

    def test_trace_generation(self):
        parcels = [
            {"parcel_id": "P1", "priority": 1, "deadline": 10},
            {"parcel_id": "P2", "priority": 2, "deadline": 10},
            {"parcel_id": "P3", "priority": 3, "deadline": 10},
            {"parcel_id": "P4", "priority": 4, "deadline": 10}
        ]
        sorted_p, trace = merge_sort_parcels(parcels, record_trace=True)
        self.assertTrue(len(trace) > 0)
        # Check that divide and merge actions exist
        actions = set(t["action"] for t in trace)
        self.assertIn("split", actions)
        self.assertIn("merge", actions)


if __name__ == "__main__":
    unittest.main()
