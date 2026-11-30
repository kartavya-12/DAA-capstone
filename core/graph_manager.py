"""
Core Graph Manager
Manages delivery locations, road network, coordinates for visual canvas, and Dijkstra routing.
"""

from typing import Dict, List, Tuple, Any, Optional
import json
from algorithms.dijkstra import dijkstra_shortest_path, reconstruct_path, dijkstra_all_pairs


class GraphManager:
    """
    Manages delivery locations and roads in an undirected weighted graph.
    """

    def __init__(self):
        # nodes: {node_id: {"name": str, "x": float, "y": float, "type": str}}
        self._nodes: Dict[str, Dict[str, Any]] = {}
        # edges: {u: {v: weight}}
        self._adj: Dict[str, Dict[str, float]] = {}

    def add_location(self, node_id: str, name: Optional[str] = None, 
                     x: float = 0.0, y: float = 0.0, node_type: str = "customer") -> None:
        """Adds a location vertex to the network."""
        node_id = str(node_id).strip()
        if not node_id:
            return
        if node_id not in self._nodes:
            self._nodes[node_id] = {
                "id": node_id,
                "name": name or node_id,
                "x": float(x),
                "y": float(y),
                "type": node_type  # 'depot' or 'customer'
            }
            self._adj[node_id] = {}

    def remove_location(self, node_id: str) -> bool:
        """Removes a location and all incident edges."""
        if node_id not in self._nodes:
            return False
            
        del self._nodes[node_id]
        if node_id in self._adj:
            del self._adj[node_id]
            
        for u in self._adj:
            if node_id in self._adj[u]:
                del self._adj[u][node_id]
        return True

    def add_road(self, u: str, v: str, distance: float) -> bool:
        """Adds an undirected weighted edge between u and v."""
        u = str(u).strip()
        v = str(v).strip()
        if not u or not v or u == v:
            return False
            
        # Ensure both endpoints exist
        if u not in self._nodes:
            self.add_location(u)
        if v not in self._nodes:
            self.add_location(v)
            
        dist = max(0.1, round(float(distance), 2))
        self._adj[u][v] = dist
        self._adj[v][u] = dist
        return True

    def remove_road(self, u: str, v: str) -> bool:
        """Removes the edge between u and v."""
        removed = False
        if u in self._adj and v in self._adj[u]:
            del self._adj[u][v]
            removed = True
        if v in self._adj and u in self._adj[v]:
            del self._adj[v][u]
            removed = True
        return removed

    def get_adjacency_list(self) -> Dict[str, List[Tuple[str, float]]]:
        """
        Converts internal adjacency representation to {u: [(v, weight), ...]}
        as expected by Dijkstra and TSP algorithms.
        """
        result: Dict[str, List[Tuple[str, float]]] = {}
        for node in self._nodes:
            result[node] = []
            if node in self._adj:
                for neighbor, dist in self._adj[node].items():
                    result[node].append((neighbor, dist))
        return result

    def get_all_locations(self) -> List[Dict[str, Any]]:
        """Returns list of all location node dicts."""
        return list(self._nodes.values())

    def get_all_roads(self) -> List[Dict[str, Any]]:
        """Returns list of unique undirected edges."""
        seen = set()
        roads = []
        for u in self._adj:
            for v, dist in self._adj[u].items():
                edge_key = tuple(sorted([u, v]))
                if edge_key not in seen:
                    seen.add(edge_key)
                    roads.append({"from": edge_key[0], "to": edge_key[1], "distance": dist})
        return roads

    def clear(self) -> None:
        """Clears all nodes and edges."""
        self._nodes.clear()
        self._adj.clear()

    def get_shortest_path_dijkstra(self, source: str, target: Optional[str] = None) -> Dict[str, Any]:
        """
        Executes Dijkstra from source. If target is provided, returns path and distance to target.
        """
        adj_list = self.get_adjacency_list()
        res = dijkstra_shortest_path(adj_list, source)
        if target:
            path = reconstruct_path(res["predecessors"], source, target)
            dist = res["distances"].get(target, "Infinity")
            res["target"] = target
            res["target_path"] = path
            res["target_distance"] = dist
        return res

    def load_from_json(self, file_path: str) -> None:
        """Loads locations and roads from a JSON dataset."""
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            self.clear()
            for loc in data.get("locations", []):
                self.add_location(
                    node_id=loc.get("id"),
                    name=loc.get("name"),
                    x=loc.get("x", 0.0),
                    y=loc.get("y", 0.0),
                    node_type=loc.get("type", "customer")
                )
            for road in data.get("roads", []):
                self.add_road(road.get("from"), road.get("to"), road.get("distance", 1.0))
