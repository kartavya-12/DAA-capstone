"""
Module 4: Delivery Route Optimization using TSP Approximation (Nearest Neighbor Heuristic)
Algorithm: Greedy Nearest Neighbor with Shortest-Path Fallback (via Dijkstra)
Time Complexity: O(V^2) for selection using distance matrix
Space Complexity: O(V) for visited set and route list
"""

from typing import Dict, List, Tuple, Any, Optional
from .dijkstra import dijkstra_all_pairs, INFINITY


def nearest_neighbor_tsp(
    graph: Dict[str, List[Tuple[str, float]]],
    depot: str,
    delivery_locations: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Computes an approximate Traveling Salesperson Tour visiting all required delivery locations
    and returning to the depot, using the Nearest Neighbor greedy heuristic.
    
    If no direct edge exists between the current node and the candidate next node,
    the shortest path distance and path vertices calculated via Dijkstra's Algorithm are used.
    
    Args:
        graph: Adjacency list representation of road network
        depot: Starting and ending location ID (e.g. 'Depot')
        delivery_locations: Specific subset of locations requiring delivery.
                            If None or empty, all nodes in graph except depot are visited.
                            
    Returns:
        Dict containing:
            - depot: Starting depot ID
            - delivery_sequence: Sequence of main delivery stops visited [depot, stop1, stop2, ..., depot]
            - full_route_path: Complete detailed hop-by-hop traversal including intermediate nodes
            - segments: List of detailed travel segments between stops
            - total_distance: Total distance traveled
            - unvisited_locations: Any locations that could not be reached
            - approximation_notes: Explanation of why Nearest Neighbor is a heuristic
    """
    if depot not in graph:
        return {
            "error": f"Depot '{depot}' does not exist in graph.",
            "total_distance": 0.0,
            "delivery_sequence": [],
            "full_route_path": [],
            "segments": [],
            "unvisited_locations": []
        }
        
    # Precompute all-pairs shortest distances and paths via Dijkstra
    # This solves the problem where a direct road does not connect two customer locations
    dist_matrix, path_matrix = dijkstra_all_pairs(graph)
    
    # Determine delivery stops to visit
    if delivery_locations is None:
        target_locations = [node for node in graph if node != depot]
    else:
        # Deduplicate and filter out depot from the unvisited targets list
        target_locations = [node for node in set(delivery_locations) if node in graph and node != depot]
        
    if not target_locations:
        return {
            "depot": depot,
            "delivery_sequence": [depot],
            "full_route_path": [depot],
            "segments": [],
            "total_distance": 0.0,
            "unvisited_locations": [],
            "approximation_notes": "No delivery locations specified. Courier stays at depot."
        }
        
    unvisited = set(target_locations)
    current_node = depot
    delivery_sequence = [depot]
    full_route_path = [depot]
    segments = []
    total_distance = 0.0
    unreachable = []
    
    # Greedy Nearest Neighbor loop
    while unvisited:
        nearest_node = None
        min_distance = INFINITY
        
        for candidate in unvisited:
            d = dist_matrix.get(current_node, {}).get(candidate, INFINITY)
            if d < min_distance:
                min_distance = d
                nearest_node = candidate
                
        if nearest_node is None or min_distance == INFINITY:
            # The remaining nodes are unreachable from current_node
            unreachable = list(unvisited)
            break
            
        # Retrieve full intermediate path from current_node to nearest_node
        hop_path = path_matrix.get(current_node, {}).get(nearest_node)
        if not hop_path:
            hop_path = [current_node, nearest_node]
            
        segments.append({
            "from_node": current_node,
            "to_node": nearest_node,
            "distance": round(min_distance, 2),
            "intermediate_path": hop_path,
            "is_direct": len(hop_path) == 2
        })
        
        total_distance += min_distance
        delivery_sequence.append(nearest_node)
        
        # Append hops to full_route_path (avoiding duplicate adjacent nodes)
        full_route_path.extend(hop_path[1:])
        
        unvisited.remove(nearest_node)
        current_node = nearest_node
        
    # Return to depot from the last visited node
    return_dist = dist_matrix.get(current_node, {}).get(depot, INFINITY)
    if return_dist != INFINITY:
        return_hop_path = path_matrix.get(current_node, {}).get(depot)
        if not return_hop_path:
            return_hop_path = [current_node, depot]
            
        segments.append({
            "from_node": current_node,
            "to_node": depot,
            "distance": round(return_dist, 2),
            "intermediate_path": return_hop_path,
            "is_direct": len(return_hop_path) == 2,
            "is_return_leg": True
        })
        total_distance += return_dist
        delivery_sequence.append(depot)
        full_route_path.extend(return_hop_path[1:])
    else:
        unreachable.append(f"Return leg to Depot '{depot}' from '{current_node}' is blocked/unreachable.")
        
    notes = (
        "Nearest Neighbor is a greedy approximation algorithm. At each step, it chooses the locally closest unvisited stop. "
        "While computationally fast (O(V^2)), it may produce suboptimal routes because it makes decisions without anticipating "
        "the cost of future legs, which can lead to an expensive return journey to the depot. "
        "An exact solution requires exponential time O(2^n * n^2) using Bellman-Held-Karp Dynamic Programming."
    )
    
    return {
        "depot": depot,
        "delivery_sequence": delivery_sequence,
        "full_route_path": full_route_path,
        "segments": segments,
        "total_distance": round(total_distance, 2),
        "unvisited_locations": unreachable,
        "total_stops": len(delivery_sequence) - 2 if len(delivery_sequence) >= 2 else 0,
        "approximation_notes": notes
    }
