"""
Module 5: Performance Testing and Benchmark Suite
Measures actual runtime of implemented algorithms using time.perf_counter().
Generates runtime comparison tables and Matplotlib graphs.
"""

import time
import json
import os
import sys
import random

# Ensure root directory is on sys.path for direct script execution
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for headless chart generation
import matplotlib.pyplot as plt
from typing import Dict, Any, List

from algorithms.merge_sort import merge_sort_parcels
from algorithms.knapsack import knapsack_01_dp
from algorithms.dijkstra import dijkstra_shortest_path
from algorithms.nearest_neighbor import nearest_neighbor_tsp
from datasets.dataset_generator import generate_dataset


def run_single_benchmark(func, *args, iterations: int = 5) -> Dict[str, float]:
    """Runs a function multiple times and calculates average time and std dev."""
    times = []
    for _ in range(iterations):
        t_start = time.perf_counter()
        func(*args)
        t_end = time.perf_counter()
        times.append(t_end - t_start)
        
    avg_time = sum(times) / len(times)
    min_time = min(times)
    max_time = max(times)
    return {
        "avg_time_ms": round(avg_time * 1000.0, 4),
        "min_time_ms": round(min_time * 1000.0, 4),
        "max_time_ms": round(max_time * 1000.0, 4),
        "iterations": iterations
    }


def execute_all_benchmarks(iterations: int = 5) -> Dict[str, Any]:
    """
    Executes actual benchmarks across all required input configurations:
    - 10 parcels / 5 delivery locations
    - 100 parcels / 20 delivery locations
    - 500 parcels / 50 delivery locations
    - 1000 parcels / 100 delivery locations
    """
    configs = [
        {"parcels": 10, "locations": 5, "capacity": 30},
        {"parcels": 100, "locations": 20, "capacity": 50},
        {"parcels": 500, "locations": 50, "capacity": 80},
        {"parcels": 1000, "locations": 100, "capacity": 100}
    ]
    
    benchmark_results = {
        "merge_sort": [],
        "knapsack": [],
        "dijkstra": [],
        "nearest_neighbor": [],
        "summary_table": []
    }
    
    print("=" * 60)
    print("Starting Comprehensive DAA Algorithm Benchmarks...")
    print("=" * 60)
    
    for cfg in configs:
        p_count = cfg["parcels"]
        loc_count = cfg["locations"]
        cap = cfg["capacity"]
        
        print(f"\n[+] Generating test dataset: {p_count} parcels, {loc_count} locations...")
        dataset = generate_dataset(num_parcels=p_count, num_locations=loc_count, seed=p_count + loc_count)
        parcels = dataset["parcels"]
        locations = dataset["locations"]
        
        # Build adjacency list for graph algorithms
        adj_list = {loc["id"]: [] for loc in locations}
        for road in dataset["roads"]:
            adj_list[road["from"]].append((road["to"], road["distance"]))
            adj_list[road["to"]].append((road["from"], road["distance"]))
            
        # 1. Merge Sort Benchmark
        print(f"  -> Testing Merge Sort (n={p_count})...")
        ms_res = run_single_benchmark(merge_sort_parcels, parcels, False, iterations=iterations)
        ms_entry = {
            "input_size": p_count,
            "metric": f"{p_count} parcels",
            "time_ms": ms_res["avg_time_ms"],
            "complexity": "O(n log n)"
        }
        benchmark_results["merge_sort"].append(ms_entry)
        
        # 2. 0/1 Knapsack Benchmark
        print(f"  -> Testing 0/1 Knapsack DP (n={p_count}, W={cap})...")
        # Run on parcels
        knap_res = run_single_benchmark(knapsack_01_dp, parcels, cap, iterations=iterations)
        knap_entry = {
            "input_size": p_count,
            "capacity": cap,
            "metric": f"{p_count} parcels, W={cap}",
            "time_ms": knap_res["avg_time_ms"],
            "complexity": "O(n * W)"
        }
        benchmark_results["knapsack"].append(knap_entry)
        
        # 3. Dijkstra Benchmark
        print(f"  -> Testing Dijkstra Shortest Path (|V|={loc_count}, |E|={len(dataset['roads'])})...")
        dijk_res = run_single_benchmark(dijkstra_shortest_path, adj_list, "Depot", False, iterations=iterations)
        dijk_entry = {
            "input_size": loc_count,
            "edges": len(dataset["roads"]),
            "metric": f"{loc_count} vertices, {len(dataset['roads'])} edges",
            "time_ms": dijk_res["avg_time_ms"],
            "complexity": "O((V + E) log V)"
        }
        benchmark_results["dijkstra"].append(dijk_entry)
        
        # 4. Nearest Neighbor TSP Benchmark
        print(f"  -> Testing Nearest Neighbor TSP (|V|={loc_count})...")
        tsp_res = run_single_benchmark(nearest_neighbor_tsp, adj_list, "Depot", None, iterations=iterations)
        tsp_entry = {
            "input_size": loc_count,
            "metric": f"{loc_count} stops",
            "time_ms": tsp_res["avg_time_ms"],
            "complexity": "O(V^2)"
        }
        benchmark_results["nearest_neighbor"].append(tsp_entry)
        
        benchmark_results["summary_table"].append({
            "parcels": p_count,
            "locations": loc_count,
            "merge_sort_ms": ms_res["avg_time_ms"],
            "knapsack_ms": knap_res["avg_time_ms"],
            "dijkstra_ms": dijk_res["avg_time_ms"],
            "nearest_neighbor_ms": tsp_res["avg_time_ms"]
        })
        
    # Save benchmark data to JSON
    os.makedirs("results", exist_ok=True)
    with open("results/benchmark_data.json", "w", encoding="utf-8") as f:
        json.dump(benchmark_results, f, indent=2)
        
    print("\n[+] Benchmark data successfully saved to results/benchmark_data.json")
    
    # Generate charts
    generate_benchmark_charts(benchmark_results)
    
    return benchmark_results


def generate_benchmark_charts(data: Dict[str, Any], output_dir: str = "results/charts"):
    """
    Generates high-quality Matplotlib visual performance charts.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # Style configurations: Clean academic aesthetic
    plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.size"] = 10
    
    # 1. Merge Sort Chart
    fig, ax = plt.subplots(figsize=(7, 4.5), dpi=300)
    sizes = [item["input_size"] for item in data["merge_sort"]]
    times = [item["time_ms"] for item in data["merge_sort"]]
    ax.plot(sizes, times, marker="o", linewidth=2.2, color="#1e3a8a", label="Merge Sort (Measured)")
    ax.set_title("Merge Sort Runtime vs Number of Parcels", fontsize=12, fontweight="bold", pad=12, color="#0f172a")
    ax.set_xlabel("Number of Parcels (n)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Execution Time (milliseconds)", fontsize=10, fontweight="bold")
    for x, y in zip(sizes, times):
        ax.annotate(f"{y:.3f} ms", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8, fontweight="bold")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(frameon=True)
    plt.tight_layout()
    ms_path = os.path.join(output_dir, "merge_sort_runtime.png")
    plt.savefig(ms_path)
    plt.close()
    
    # 2. Knapsack Chart
    fig, ax = plt.subplots(figsize=(7, 4.5), dpi=300)
    sizes = [item["input_size"] for item in data["knapsack"]]
    times = [item["time_ms"] for item in data["knapsack"]]
    ax.plot(sizes, times, marker="s", linewidth=2.2, color="#0284c7", label="0/1 Knapsack DP (Measured)")
    ax.set_title("0/1 Knapsack DP Runtime vs Number of Parcels", fontsize=12, fontweight="bold", pad=12, color="#0f172a")
    ax.set_xlabel("Number of Parcels (n)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Execution Time (milliseconds)", fontsize=10, fontweight="bold")
    for x, y in zip(sizes, times):
        ax.annotate(f"{y:.2f} ms", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8, fontweight="bold")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(frameon=True)
    plt.tight_layout()
    knap_path = os.path.join(output_dir, "knapsack_runtime.png")
    plt.savefig(knap_path)
    plt.close()

    # 3. Dijkstra Chart
    fig, ax = plt.subplots(figsize=(7, 4.5), dpi=300)
    sizes = [item["input_size"] for item in data["dijkstra"]]
    times = [item["time_ms"] for item in data["dijkstra"]]
    ax.plot(sizes, times, marker="^", linewidth=2.2, color="#059669", label="Dijkstra's Algorithm (Measured)")
    ax.set_title("Dijkstra Runtime vs Number of Vertices (Locations)", fontsize=12, fontweight="bold", pad=12, color="#0f172a")
    ax.set_xlabel("Number of Locations (|V|)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Execution Time (milliseconds)", fontsize=10, fontweight="bold")
    for x, y in zip(sizes, times):
        ax.annotate(f"{y:.3f} ms", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8, fontweight="bold")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(frameon=True)
    plt.tight_layout()
    dijk_path = os.path.join(output_dir, "dijkstra_runtime.png")
    plt.savefig(dijk_path)
    plt.close()

    # 4. Nearest Neighbor TSP Chart
    fig, ax = plt.subplots(figsize=(7, 4.5), dpi=300)
    sizes = [item["input_size"] for item in data["nearest_neighbor"]]
    times = [item["time_ms"] for item in data["nearest_neighbor"]]
    ax.plot(sizes, times, marker="D", linewidth=2.2, color="#d97706", label="Nearest Neighbor TSP (Measured)")
    ax.set_title("Nearest Neighbor TSP Runtime vs Number of Locations", fontsize=12, fontweight="bold", pad=12, color="#0f172a")
    ax.set_xlabel("Number of Locations (|V|)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Execution Time (milliseconds)", fontsize=10, fontweight="bold")
    for x, y in zip(sizes, times):
        ax.annotate(f"{y:.2f} ms", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8, fontweight="bold")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(frameon=True)
    plt.tight_layout()
    tsp_path = os.path.join(output_dir, "nearest_neighbor_runtime.png")
    plt.savefig(tsp_path)
    plt.close()

    # 5. Combined Comparative Bar Chart
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    categories = [f"Size {i+1}\n({r['parcels']}P / {r['locations']}L)" for i, r in enumerate(data["summary_table"])]
    x_indices = range(len(categories))
    width = 0.2
    
    ms_times = [r["merge_sort_ms"] for r in data["summary_table"]]
    knap_times = [r["knapsack_ms"] for r in data["summary_table"]]
    dijk_times = [r["dijkstra_ms"] for r in data["summary_table"]]
    tsp_times = [r["nearest_neighbor_ms"] for r in data["summary_table"]]
    
    ax.bar([x - 1.5 * width for x in x_indices], ms_times, width, label="Merge Sort O(n log n)", color="#1e3a8a")
    ax.bar([x - 0.5 * width for x in x_indices], knap_times, width, label="0/1 Knapsack O(nW)", color="#0284c7")
    ax.bar([x + 0.5 * width for x in x_indices], dijk_times, width, label="Dijkstra O((V+E)logV)", color="#059669")
    ax.bar([x + 1.5 * width for x in x_indices], tsp_times, width, label="Nearest Neighbor TSP O(V²)", color="#d97706")
    
    ax.set_title("DAA Algorithm Runtime Comparison across Input Scales", fontsize=12, fontweight="bold", pad=12, color="#0f172a")
    ax.set_xlabel("Dataset Scale (Parcels / Locations)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Execution Time (milliseconds)", fontsize=10, fontweight="bold")
    ax.set_xticks(list(x_indices))
    ax.set_xticklabels(categories)
    ax.grid(True, linestyle="--", alpha=0.6, axis="y")
    ax.legend(frameon=True)
    plt.tight_layout()
    comp_path = os.path.join(output_dir, "algorithm_comparison.png")
    plt.savefig(comp_path)
    plt.close()

    print(f"[+] All 5 runtime comparison charts generated in {output_dir}")


if __name__ == "__main__":
    execute_all_benchmarks(iterations=5)
