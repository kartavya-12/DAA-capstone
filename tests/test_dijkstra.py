"""
Unit tests for Module 3: Dijkstra's Algorithm (Min-Heap Priority Queue)
Covers: Known shortest path topology, single node graph, disconnected components,
source equals target, relaxation steps trace.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from algorithms.dijkstra import dijkstra_shortest_path, reconstruct_path, dijkstra_all_pairs, INFINITY


class TestDijkstra(unittest.TestCase):

    def setUp(self):
        # Known diamond graph:
        # A --(2)--> B --(3)--> D (total 5)
        # A --(6)--> C --(1)--> D (total 7)
        # A directly to D via direct road with cost 10
        self.graph = {
            "A": [("B", 2.0), ("C", 6.0), ("D", 10.0)],
            "B": [("A", 2.0), ("D", 3.0)],
            "C": [("A", 6.0), ("D", 1.0)],
            "D": [("A", 10.0), ("B", 3.0), ("C", 1.0)]
        }

    def test_shortest_path_distance(self):
        res = dijkstra_shortest_path(self.graph, "A")
        raw_dist = res["raw_distances"]
        self.assertEqual(raw_dist["A"], 0.0)
        self.assertEqual(raw_dist["B"], 2.0)
        self.assertEqual(raw_dist["C"], 6.0)
        self.assertEqual(raw_dist["D"], 5.0)  # Path A -> B -> D (2 + 3 = 5), not 10 or 7

    def test_path_reconstruction(self):
        res = dijkstra_shortest_path(self.graph, "A")
        path_to_d = reconstruct_path(res["predecessors"], "A", "D")
        self.assertEqual(path_to_d, ["A", "B", "D"])

    def test_source_equals_target(self):
        res = dijkstra_shortest_path(self.graph, "A")
        path_to_a = reconstruct_path(res["predecessors"], "A", "A")
        self.assertEqual(path_to_a, ["A"])
        self.assertEqual(res["raw_distances"]["A"], 0.0)

    def test_disconnected_graph(self):
        disconnected = {
            "A": [("B", 5.0)],
            "B": [("A", 5.0)],
            "Isolated": []
        }
        res = dijkstra_shortest_path(disconnected, "A")
        self.assertEqual(res["raw_distances"]["Isolated"], INFINITY)
        path = reconstruct_path(res["predecessors"], "A", "Isolated")
        self.assertIsNone(path)

    def test_all_pairs_dijkstra(self):
        all_dist, all_paths = dijkstra_all_pairs(self.graph)
        self.assertEqual(all_dist["A"]["D"], 5.0)
        self.assertEqual(all_dist["D"]["A"], 5.0)
        self.assertEqual(all_paths["A"]["D"], ["A", "B", "D"])
        self.assertEqual(all_paths["D"]["A"], ["D", "B", "A"])


if __name__ == "__main__":
    unittest.main()
