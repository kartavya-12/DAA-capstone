"""
Unit tests for Module 2: 0/1 Knapsack Dynamic Programming
Covers: Normal cases, capacity zero, capacity smaller than all items, capacity exceeding all items,
backtracking validation, remaining capacity computation.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from algorithms.knapsack import knapsack_01_dp


class TestKnapsackDP(unittest.TestCase):

    def test_empty_parcels(self):
        res = knapsack_01_dp([], 20)
        self.assertEqual(res["max_value"], 0)
        self.assertEqual(res["selected_parcels"], [])
        self.assertEqual(res["total_weight"], 0)
        self.assertEqual(res["remaining_capacity"], 20)

    def test_zero_capacity(self):
        parcels = [{"parcel_id": "P1", "weight": 5, "value": 100}]
        res = knapsack_01_dp(parcels, 0)
        self.assertEqual(res["max_value"], 0)
        self.assertEqual(res["selected_parcels"], [])
        self.assertEqual(len(res["rejected_parcels"]), 1)
        self.assertEqual(res["remaining_capacity"], 0)

    def test_known_optimal_solution(self):
        # Classic textbook knapsack instance:
        # Items: (wt=2, val=3), (wt=3, val=4), (wt=4, val=5), (wt=5, val=6)
        # Capacity = 5 -> optimal subset is {wt=2, val=3} and {wt=3, val=4} -> Total val = 7
        parcels = [
            {"parcel_id": "P1", "weight": 2, "value": 3.0},
            {"parcel_id": "P2", "weight": 3, "value": 4.0},
            {"parcel_id": "P3", "weight": 4, "value": 5.0},
            {"parcel_id": "P4", "weight": 5, "value": 6.0}
        ]
        res = knapsack_01_dp(parcels, 5)
        self.assertEqual(res["max_value"], 7.0)
        self.assertEqual(res["total_weight"], 5)
        self.assertEqual(res["remaining_capacity"], 0)
        selected_ids = set(p["parcel_id"] for p in res["selected_parcels"])
        self.assertEqual(selected_ids, {"P1", "P2"})

    def test_capacity_smaller_than_all_items(self):
        # Capacity is 2, all parcels weight 5 or 10 -> none can be picked
        parcels = [
            {"parcel_id": "P1", "weight": 5, "value": 100},
            {"parcel_id": "P2", "weight": 10, "value": 300}
        ]
        res = knapsack_01_dp(parcels, 2)
        self.assertEqual(res["max_value"], 0)
        self.assertEqual(len(res["selected_parcels"]), 0)
        self.assertEqual(len(res["rejected_parcels"]), 2)
        self.assertEqual(res["remaining_capacity"], 2)

    def test_capacity_exceeding_all_items(self):
        # Vehicle capacity is large enough to carry all parcels
        parcels = [
            {"parcel_id": "P1", "weight": 2, "value": 50},
            {"parcel_id": "P2", "weight": 3, "value": 80},
            {"parcel_id": "P3", "weight": 5, "value": 120}
        ]
        res = knapsack_01_dp(parcels, 50)
        self.assertEqual(res["max_value"], 250.0)
        self.assertEqual(len(res["selected_parcels"]), 3)
        self.assertEqual(len(res["rejected_parcels"]), 0)
        self.assertEqual(res["total_weight"], 10)
        self.assertEqual(res["remaining_capacity"], 40)

    def test_backtracking_and_dp_table(self):
        parcels = [
            {"parcel_id": "P1", "weight": 3, "value": 30},
            {"parcel_id": "P2", "weight": 4, "value": 50}
        ]
        res = knapsack_01_dp(parcels, 7)
        self.assertEqual(res["max_value"], 80)
        self.assertTrue(len(res["backtracking_steps"]) > 0)
        self.assertTrue(len(res["dp_table"]) > 0)


if __name__ == "__main__":
    unittest.main()
