"""
Unit tests for Module 4: Nearest Neighbor TSP Approximation Heuristic
Covers: Tour validity, starting and ending at depot, visiting all required stops,
distance summation, shortest-path fallback via Dijkstra.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from algorithms.nearest_neighbor import nearest_neighbor_tsp


class TestNearestNeighborTSP(unittest.TestCase):

    def setUp(self):
        # Connected 4-node ring:
        # Depot --(2)--> N1 --(3)--> N2 --(4)--> N3 --(5)--> Depot
        # Plus chords: N1 --(10)--> N3
        self.graph = {
            "Depot": [("N1", 2.0), ("N3", 5.0)],
            "N1": [("Depot", 2.0), ("N2", 3.0), ("N3", 10.0)],
            "N2": [("N1", 3.0), ("N3", 4.0)],
            "N3": [("Depot", 5.0), ("N2", 4.0), ("N1", 10.0)]
        }

    def test_tour_starts_and_ends_at_depot(self):
        res = nearest_neighbor_tsp(self.graph, depot="Depot")
        seq = res["delivery_sequence"]
        self.assertEqual(seq[0], "Depot")
        self.assertEqual(seq[-1], "Depot")

    def test_visits_all_required_nodes(self):
        res = nearest_neighbor_tsp(self.graph, depot="Depot")
        seq = res["delivery_sequence"]
        visited_nodes = set(seq)
        expected_nodes = {"Depot", "N1", "N2", "N3"}
        self.assertEqual(visited_nodes, expected_nodes)

    def test_subset_delivery_locations(self):
        # Only visit N2
        res = nearest_neighbor_tsp(self.graph, depot="Depot", delivery_locations=["N2"])
        seq = res["delivery_sequence"]
        self.assertEqual(seq, ["Depot", "N2", "Depot"])
        # Should have taken shortest path Depot -> N1 -> N2 (2 + 3 = 5km) and return (5km), total 10km
        self.assertAlmostEqual(res["total_distance"], 10.0)

    def test_empty_delivery_locations(self):
        res = nearest_neighbor_tsp(self.graph, depot="Depot", delivery_locations=[])
        self.assertEqual(res["delivery_sequence"], ["Depot"])
        self.assertEqual(res["total_distance"], 0.0)

    def test_segment_distances_sum_to_total(self):
        res = nearest_neighbor_tsp(self.graph, depot="Depot")
        total_from_segs = sum(s["distance"] for s in res["segments"])
        self.assertAlmostEqual(res["total_distance"], round(total_from_segs, 2))


if __name__ == "__main__":
    unittest.main()
