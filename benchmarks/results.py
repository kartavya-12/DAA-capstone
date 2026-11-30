"""
Benchmark Results Formatter and Analyzer
Provides formatted tables and complexity explanations for the university report and viva.
"""

import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from typing import Dict, Any


def load_benchmark_results(file_path: str = "results/benchmark_data.json") -> Dict[str, Any]:
    """Loads recorded benchmark data from JSON file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Benchmark data file not found at: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def print_formatted_results_table(data: Dict[str, Any]) -> None:
    """Prints a clean ASCII table of measured runtimes."""
    print("\n" + "=" * 90)
    print("MINI-COURIER PLANNER: EMPIRICAL PERFORMANCE BENCHMARK REPORT")
    print("=" * 90)
    print(f"{'Scale':<8} | {'Parcels':<8} | {'Locations':<10} | {'Merge Sort (ms)':<16} | {'Knapsack (ms)':<14} | {'Dijkstra (ms)':<14} | {'NN TSP (ms)':<12}")
    print("-" * 90)
    for i, row in enumerate(data.get("summary_table", [])):
        scale_name = f"Scale {i+1}"
        p = row["parcels"]
        l = row["locations"]
        ms = f"{row['merge_sort_ms']:.4f}"
        kn = f"{row['knapsack_ms']:.4f}"
        dj = f"{row['dijkstra_ms']:.4f}"
        tsp = f"{row['nearest_neighbor_ms']:.4f}"
        print(f"{scale_name:<8} | {p:<8} | {l:<10} | {ms:<16} | {kn:<14} | {dj:<14} | {tsp:<12}")
    print("=" * 90)


if __name__ == "__main__":
    try:
        data = load_benchmark_results()
        print_formatted_results_table(data)
    except FileNotFoundError:
        print("No benchmark results found. Run benchmarks/benchmark.py first.")
