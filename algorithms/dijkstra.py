"""
Module 3: Shortest Path calculation using Dijkstra's Algorithm
Algorithm: Dijkstra's Single-Source Shortest Path using Min-Heap Priority Queue
Time Complexity: O((V + E) log V) where V = vertices (locations), E = edges (roads)
Space Complexity: O(V + E) for adjacency list, distances, predecessors, and heap
"""

import heapq
from typing import Dict, List, Tuple, Any, Optional

INFINITY = float("inf")


def dijkstra_shortest_path(
    graph: Dict[str, List[Tuple[str, float]]],
    source: str,
    record_trace: bool = True
) -> Dict[str, Any]:
    """
    Computes shortest paths from a source location to all other reachable nodes in the graph.
    
    Args:
        graph: Adjacency list representation: {node: [(neighbor, weight), ...]}
        source: Starting vertex/location ID
        record_trace: Whether to capture step-by-step edge relaxation history
        
    Returns:
        Dict containing:
            - source: Source vertex ID
            - distances: Dict mapping each vertex to its shortest distance from source
            - predecessors: Dict mapping each vertex to its previous node on the shortest path
            - visited_order: List of nodes in the order they were finalized
            - relaxation_trace: List of relaxation steps
    """
    if source not in graph:
        return {
            "source": source,
            "distances": {},
            "predecessors": {},
            "visited_order": [],
            "relaxation_trace": [f"Source node '{source}' does not exist in graph."]
        }
        
    # Initialize distances to infinity and predecessors to None
    distances: Dict[str, float] = {node: INFINITY for node in graph}
    predecessors: Dict[str, Optional[str]] = {node: None for node in graph}
    distances[source] = 0.0
    
    # Priority queue storing tuples of (current_shortest_distance, vertex)
    priority_queue: List[Tuple[float, str]] = []
    heapq.heappush(priority_queue, (0.0, source))
    
    visited = set()
    visited_order = []
    relaxation_trace = []
    
    while priority_queue:
        current_dist, u = heapq.heappop(priority_queue)
        
        # If node already settled with a smaller distance, skip
        if u in visited:
            continue
            
        visited.add(u)
        visited_order.append(u)
        
        # Explore neighbors
        for neighbor, weight in graph.get(u, []):
            if neighbor not in graph:
                continue
                
            # Relaxation step: Check if path through u offers a shorter path to neighbor
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                old_dist = distances[neighbor]
                distances[neighbor] = new_dist
                predecessors[neighbor] = u
                heapq.heappush(priority_queue, (new_dist, neighbor))
                
                if record_trace and len(relaxation_trace) < 100:
                    relaxation_trace.append({
                        "from_node": u,
                        "to_node": neighbor,
                        "edge_weight": weight,
                        "old_distance": "inf" if old_dist == INFINITY else round(old_dist, 2),
                        "new_distance": round(new_dist, 2),
                        "relaxed": True
                    })
            else:
                if record_trace and len(relaxation_trace) < 100:
                    relaxation_trace.append({
                        "from_node": u,
                        "to_node": neighbor,
                        "edge_weight": weight,
                        "current_distance": round(distances[neighbor], 2),
                        "relaxed": False,
                        "reason": "Existing path is already shorter or equal"
                    })
                    
    return {
        "source": source,
        "distances": {node: (round(d, 2) if d != INFINITY else "Infinity") for node, d in distances.items()},
        "raw_distances": distances,
        "predecessors": predecessors,
        "visited_order": visited_order,
        "relaxation_trace": relaxation_trace
    }


def reconstruct_path(predecessors: Dict[str, Optional[str]], source: str, target: str) -> Optional[List[str]]:
    """
    Reconstructs the shortest path from source to target using the predecessors dictionary.
    Returns None if target is unreachable from source.
    """
    if target not in predecessors:
        return None
    if source == target:
        return [source]
        
    path = []
    curr: Optional[str] = target
    
    while curr is not None:
        path.append(curr)
        if curr == source:
            break
        curr = predecessors.get(curr)
        
    if not path or path[-1] != source:
        # Target was not reached from source
        return None
        
    path.reverse()
    return path


def dijkstra_all_pairs(graph: Dict[str, List[Tuple[str, float]]]) -> Tuple[Dict[str, Dict[str, float]], Dict[str, Dict[str, Optional[List[str]]]]]:
    """
    Computes all-pairs shortest distances and paths by invoking Dijkstra from every vertex.
    Used for TSP nearest neighbor lookup when no direct road exists between locations.
    
    Returns:
        (distance_matrix, paths_matrix)
    """
    all_distances: Dict[str, Dict[str, float]] = {}
    all_paths: Dict[str, Dict[str, Optional[List[str]]]] = {}
    
    for node in graph:
        res = dijkstra_shortest_path(graph, node, record_trace=False)
        raw_dist = res["raw_distances"]
        preds = res["predecessors"]
        
        all_distances[node] = raw_dist
        all_paths[node] = {}
        for target in graph:
            if raw_dist.get(target, INFINITY) != INFINITY:
                all_paths[node][target] = reconstruct_path(preds, node, target)
            else:
                all_paths[node][target] = None
                
    return all_distances, all_paths
