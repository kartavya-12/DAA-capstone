"""
Mini-Courier Planner - Interactive CLI Application & University Viva Demonstration Tool
Author: K.R. Mangalam University DAA Capstone Student
Description: Complete terminal interface demonstrating manual implementations of:
             1. Merge Sort (Parcel Prioritization)
             2. 0/1 Knapsack DP (Optimal Packing)
             3. Dijkstra's Algorithm (Shortest Paths)
             4. Nearest Neighbor TSP Heuristic (Route Optimization)
             5. Performance Benchmarks
"""

import sys
import os
import json

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from core.parcel_manager import ParcelManager
from core.graph_manager import GraphManager
from core.courier_planner import CourierPlanner
from algorithms.merge_sort import merge_sort_parcels
from algorithms.knapsack import knapsack_01_dp
from algorithms.dijkstra import dijkstra_shortest_path, reconstruct_path
from algorithms.nearest_neighbor import nearest_neighbor_tsp
from benchmarks.benchmark import execute_all_benchmarks
from benchmarks.results import load_benchmark_results, print_formatted_results_table


def print_header(title: str):
    print("\n" + "=" * 75)
    print(f" {title.upper()}")
    print("=" * 75)


def demo_merge_sort(pm: ParcelManager):
    print_header("Module 1: Parcel Prioritization using Merge Sort O(n log n)")
    parcels = pm.get_all_parcels()
    print(f"Total Parcels in Queue: {len(parcels)}\n")
    
    print(f"{'ID':<6} | {'Customer Name':<18} | {'Destination':<10} | {'Weight':<8} | {'Deadline':<10} | {'Priority':<8} | {'Value':<8}")
    print("-" * 75)
    for p in parcels[:8]:
        print(f"{p['parcel_id']:<6} | {p['customer_name']:<18} | {p['destination']:<10} | {p['weight']} kg{'':<4} | {p['deadline']}:00 hrs{'':<2} | {p['priority']}{'':<7} | ₹{p['value']:.2f}")
    if len(parcels) > 8:
        print(f"... and {len(parcels) - 8} more parcels.")
        
    print("\n[+] Executing Manual Divide-and-Conquer Merge Sort...")
    sorted_p, trace = merge_sort_parcels(parcels, record_trace=True)
    
    print("\n[+] SORTED PARCELS (Primary: Higher Priority First, Secondary: Earlier Deadline First):")
    print("-" * 75)
    print(f"{'Rank':<6} | {'ID':<6} | {'Customer Name':<18} | {'Destination':<10} | {'Priority':<8} | {'Deadline':<10} | {'Value':<8}")
    print("-" * 75)
    for rank, p in enumerate(sorted_p[:8], start=1):
        print(f"#{rank:<5} | {p['parcel_id']:<6} | {p['customer_name']:<18} | {p['destination']:<10} | {p['priority']}{'':<7} | {p['deadline']}:00 hrs{'':<2} | ₹{p['value']:.2f}")
        
    print(f"\n[+] Recursive Merging Steps Sample (First 3 recorded merge operations):")
    merge_steps = [s for s in trace if s["action"] == "merge"][:3]
    for s in merge_steps:
        print(f"  * [Depth {s['depth']}] Merged {s['left_ids']} with {s['right_ids']} -> {s['merged_ids']}")


def demo_knapsack(pm: ParcelManager):
    print_header("Module 2: Optimal Package Selection using 0/1 Knapsack DP O(n*W)")
    capacity = 25
    parcels = pm.get_all_parcels()
    print(f"Total Available Parcels: {len(parcels)}")
    print(f"Courier Vehicle Maximum Payload Capacity: {capacity} kg\n")
    
    print("[+] Constructing Bottom-Up Dynamic Programming Table dp[i][w]...")
    res = knapsack_01_dp(parcels, capacity)
    
    print(f"\nOptimal Delivery Revenue: ₹{res['max_value']:.2f}")
    print(f"Total Weight Packed:     {res['total_weight']} kg / {capacity} kg")
    print(f"Remaining Vehicle Space: {res['remaining_capacity']} kg")
    print(f"Parcels Selected:        {len(res['selected_parcels'])}")
    print(f"Parcels Deferred:        {len(res['rejected_parcels'])}\n")
    
    print("SELECTED PARCELS:")
    print("-" * 60)
    for p in res['selected_parcels']:
        print(f"  [✓] {p['parcel_id']} ({p['customer_name']}) -> {p['destination']} | {p['weight']}kg | ₹{p['value']:.2f}")
        
    print("\nBACKTRACKING DECISION TRACE (Sample):")
    for step in res['backtracking_steps'][:4]:
        print(f"  -> {step}")


def demo_dijkstra(gm: GraphManager):
    print_header("Module 3: Shortest Path calculation using Dijkstra's Algorithm O((V+E)log V)")
    adj_list = gm.get_adjacency_list()
    source = "Depot"
    print(f"Source Node: '{source}'")
    print(f"Total Network Vertices: {len(adj_list)}")
    print(f"Total Road Edges:       {len(gm.get_all_roads())}\n")
    
    res = dijkstra_shortest_path(adj_list, source, record_trace=True)
    
    print("SHORTEST DISTANCES FROM DEPOT:")
    print("-" * 65)
    print(f"{'Target Location':<22} | {'Shortest Distance':<18} | {'Path Traversed':<20}")
    print("-" * 65)
    for node, dist in res['distances'].items():
        path = reconstruct_path(res['predecessors'], source, node)
        path_str = " -> ".join(path) if path else "Unreachable"
        d_str = f"{dist} km" if dist != "Infinity" else "Infinity"
        print(f"{node:<22} | {d_str:<18} | {path_str:<20}")
        
    print("\nEDGE RELAXATION TRACE SAMPLE:")
    for step in res['relaxation_trace'][:4]:
        if step.get('relaxed'):
            print(f"  * Relaxed ({step['from_node']} -> {step['to_node']}): new dist = {step['new_distance']} km (via weight {step['edge_weight']} km)")


def demo_tsp(gm: GraphManager):
    print_header("Module 4: Delivery Route Optimization using Nearest Neighbor TSP O(V^2)")
    adj_list = gm.get_adjacency_list()
    depot = "Depot"
    print(f"Starting Depot: '{depot}'")
    
    res = nearest_neighbor_tsp(adj_list, depot)
    
    print(f"\nTotal Circuit Distance: {res['total_distance']:.2f} km")
    print(f"Total Customer Stops:   {res['total_stops']}")
    print(f"Ordered Stop Sequence:  {' -> '.join(res['delivery_sequence'])}\n")
    
    print("JOURNEY SEGMENTS BREAKDOWN:")
    print("-" * 75)
    print(f"{'Leg':<6} | {'Origin':<14} | {'Destination':<14} | {'Distance':<10} | {'Road Traversal':<22}")
    print("-" * 75)
    for i, seg in enumerate(res['segments'], start=1):
        ret_tag = " (Return)" if seg.get('is_return_leg') else ""
        path_str = " -> ".join(seg['intermediate_path'])
        print(f"#{i:<5} | {seg['from_node']:<14} | {seg['to_node'] + ret_tag:<14} | {seg['distance']:.1f} km{'':<3} | {path_str:<22}")


def demo_full_pipeline(planner: CourierPlanner):
    print_header("Integrated End-to-End Courier Planning Execution")
    capacity = 25
    depot = "Depot"
    
    plan = planner.generate_full_delivery_plan(capacity, depot)
    summary = plan["summary"]
    
    print(f"Total Parcels in System:     {summary['total_parcels']}")
    print(f"Parcels Packed in Vehicle:   {summary['packed_parcels_count']}")
    print(f"Vehicle Capacity Utilized:   {summary['utilized_capacity']} kg / {summary['vehicle_capacity']} kg ({summary['remaining_capacity']} kg free)")
    print(f"Total Revenue Generated:     ₹{summary['total_delivery_value']:.2f}")
    print(f"Number of Delivery Hubs:     {summary['stops_count']}")
    print(f"Total Route Distance:        {summary['total_delivery_distance']:.2f} km")
    print(f"Complete Delivery Tour:      {' -> '.join(summary['route_sequence'])}")
    print("\n[+] Full algorithmic plan generated and validated successfully!")


def main():
    # Initialize Core Managers
    pm = ParcelManager()
    gm = GraphManager()
    planner = CourierPlanner(pm, gm)
    
    # Load small dataset by default
    small_path = os.path.join(os.path.dirname(__file__), "datasets", "small_dataset.json")
    if os.path.exists(small_path):
        pm.load_from_json(small_path)
        gm.load_from_json(small_path)
        
    # Check if run with --demo
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        print("\n" + "=" * 75)
        print(" MINI-COURIER PLANNER: AUTOMATED CLI CAPSTONE DEMONSTRATION")
        print(" Academic Assignment for K.R. Mangalam University")
        print("=" * 75)
        demo_merge_sort(pm)
        demo_knapsack(pm)
        demo_dijkstra(gm)
        demo_tsp(gm)
        demo_full_pipeline(planner)
        print("\n[✓] All manual algorithm demonstrations completed successfully.\n")
        return

    while True:
        print("\n" + "=" * 70)
        print("      MINI-COURIER PLANNER - DAA CAPSTONE CLI DEMO")
        print("             K.R. Mangalam University")
        print("=" * 70)
        print(" 1. Module 1: Parcel Prioritization (Merge Sort)")
        print(" 2. Module 2: Vehicle Packing Optimization (0/1 Knapsack DP)")
        print(" 3. Module 3: Shortest Path Routing (Dijkstra's Algorithm)")
        print(" 4. Module 4: Delivery Route Tour (Nearest Neighbor TSP)")
        print(" 5. Full Pipeline: End-to-End Courier Planning")
        print(" 6. Module 5: Performance Benchmarks & Runtime Tables")
        print(" 7. Switch Dataset (Small / Medium / Large)")
        print(" 8. Exit")
        print("=" * 70)
        
        choice = input("Enter choice (1-8): ").strip()
        
        if choice == "1":
            demo_merge_sort(pm)
        elif choice == "2":
            demo_knapsack(pm)
        elif choice == "3":
            demo_dijkstra(gm)
        elif choice == "4":
            demo_tsp(gm)
        elif choice == "5":
            demo_full_pipeline(planner)
        elif choice == "6":
            try:
                data = load_benchmark_results()
                print_formatted_results_table(data)
            except FileNotFoundError:
                print("\n[+] Benchmark file not found. Running benchmark suite now...")
                execute_all_benchmarks(iterations=3)
        elif choice == "7":
            print("\nSelect Dataset:")
            print("  [s] Small Dataset (10 parcels, 5 locations) [Default]")
            print("  [m] Medium Dataset (100 parcels, 20 locations)")
            print("  [l] Large Dataset (500 parcels, 50 locations)")
            ds_choice = input("Choice (s/m/l): ").strip().lower()
            name_map = {"s": "small_dataset.json", "m": "medium_dataset.json", "l": "large_dataset.json"}
            target_file = name_map.get(ds_choice, "small_dataset.json")
            path = os.path.join(os.path.dirname(__file__), "datasets", target_file)
            pm.clear()
            gm.clear()
            pm.load_from_json(path)
            gm.load_from_json(path)
            print(f"\n[+] Loaded {target_file}: {pm.count()} parcels, {len(gm.get_all_locations())} locations.")
        elif choice == "8":
            print("\nExiting Mini-Courier Planner CLI. Good luck on your DAA viva!")
            break
        else:
            print("Invalid selection. Please choose an option between 1 and 8.")


if __name__ == "__main__":
    main()
