"""
Core Courier Planner
Orchestrates the entire end-to-end planning pipeline integrating:
- Module 1: Parcel Prioritization (Merge Sort)
- Module 2: Vehicle Packing Optimization (0/1 Knapsack DP)
- Module 3: Shortest Path Routing (Dijkstra)
- Module 4: Route Optimization (Nearest Neighbor TSP)
"""

from typing import Dict, Any, List, Optional
from .parcel_manager import ParcelManager
from .graph_manager import GraphManager
from algorithms.knapsack import knapsack_01_dp
from algorithms.nearest_neighbor import nearest_neighbor_tsp


class CourierPlanner:
    """
    Main controller uniting parcel management, road graph, and algorithmic optimization.
    """

    def __init__(self, parcel_manager: Optional[ParcelManager] = None, graph_manager: Optional[GraphManager] = None):
        self.parcel_manager = parcel_manager or ParcelManager()
        self.graph_manager = graph_manager or GraphManager()

    def generate_full_delivery_plan(self, vehicle_capacity: int, depot_id: str) -> Dict[str, Any]:
        """
        Executes the complete algorithmic courier planning workflow.
        
        Step 1: Sort & prioritize parcels using Merge Sort (O(n log n)).
        Step 2: Pack vehicle with optimal value parcels using 0/1 Knapsack DP (O(n * W)).
        Step 3: Extract unique destination stops for packed parcels.
        Step 4: Compute TSP delivery route using Nearest Neighbor with Dijkstra fallback (O(V^2)).
        
        Returns consolidated report suitable for dashboard display and academic viva demonstration.
        """
        # Step 1: Merge Sort Prioritization
        sorted_parcels, sort_trace = self.parcel_manager.get_sorted_parcels(record_trace=True)
        
        # Step 2: 0/1 Knapsack Packing Optimization
        # We run knapsack on the sorted parcels
        knapsack_result = knapsack_01_dp(sorted_parcels, vehicle_capacity)
        selected_parcels = knapsack_result["selected_parcels"]
        rejected_parcels = knapsack_result["rejected_parcels"]
        
        # Step 3: Destination collection
        destinations = set()
        for p in selected_parcels:
            dest = p.get("destination")
            if dest and dest != depot_id:
                destinations.add(dest)
        destinations_list = list(destinations)
        
        # Step 4: Nearest Neighbor TSP Routing
        adj_list = self.graph_manager.get_adjacency_list()
        
        # If depot doesn't exist, pick the first available location as fallback
        locations = self.graph_manager.get_all_locations()
        if depot_id not in adj_list and locations:
            depot_id = locations[0]["id"]
            
        tsp_result = nearest_neighbor_tsp(
            graph=adj_list,
            depot=depot_id,
            delivery_locations=destinations_list
        )
        
        # High-level metrics
        total_parcels = len(sorted_parcels)
        packed_count = len(selected_parcels)
        rejected_count = len(rejected_parcels)
        total_value = knapsack_result["max_value"]
        total_weight = knapsack_result["total_weight"]
        remaining_capacity = knapsack_result["remaining_capacity"]
        total_distance = tsp_result.get("total_distance", 0.0)
        route_sequence = tsp_result.get("delivery_sequence", [])
        
        return {
            "summary": {
                "total_parcels": total_parcels,
                "packed_parcels_count": packed_count,
                "rejected_parcels_count": rejected_count,
                "vehicle_capacity": vehicle_capacity,
                "utilized_capacity": total_weight,
                "remaining_capacity": remaining_capacity,
                "total_delivery_value": total_value,
                "total_delivery_distance": total_distance,
                "depot": depot_id,
                "stops_count": len(destinations_list),
                "route_sequence": route_sequence
            },
            "sorting_module": {
                "algorithm": "Merge Sort",
                "time_complexity": "O(n log n)",
                "space_complexity": "O(n)",
                "sorted_parcels": sorted_parcels,
                "sort_trace": sort_trace
            },
            "knapsack_module": {
                "algorithm": "0/1 Knapsack (Dynamic Programming)",
                "time_complexity": "O(n * W)",
                "space_complexity": "O(n * W)",
                "selected_parcels": selected_parcels,
                "rejected_parcels": rejected_parcels,
                "max_value": total_value,
                "total_weight": total_weight,
                "remaining_capacity": remaining_capacity,
                "dp_table": knapsack_result["dp_table"],
                "dp_dimensions": knapsack_result.get("dp_dimensions"),
                "backtracking_steps": knapsack_result["backtracking_steps"],
                "explanation": knapsack_result["explanation"]
            },
            "routing_module": {
                "algorithm": "Nearest Neighbor Heuristic (with Dijkstra shortest-path fallback)",
                "time_complexity": "O(V^2)",
                "space_complexity": "O(V)",
                "depot": depot_id,
                "delivery_stops": destinations_list,
                "delivery_sequence": route_sequence,
                "full_route_path": tsp_result.get("full_route_path", []),
                "segments": tsp_result.get("segments", []),
                "total_distance": total_distance,
                "unvisited_locations": tsp_result.get("unvisited_locations", []),
                "approximation_notes": tsp_result.get("approximation_notes", "")
            }
        }
