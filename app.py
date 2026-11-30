"""
Mini-Courier Planner - Flask Web Application
Connects the manual Python algorithms to the modern responsive logistics dashboard.
"""

import os
import sys
import json
from flask import Flask, render_template, request, jsonify, send_from_directory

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
from datasets.dataset_generator import generate_dataset

app = Flask(__name__, template_folder="templates", static_folder="static")
app.config["SECRET_KEY"] = "kr-mangalam-daa-capstone-secret-2026"

# Initialize singletons for in-memory session
parcel_mgr = ParcelManager()
graph_mgr = GraphManager()
planner = CourierPlanner(parcel_mgr, graph_mgr)

# Load small dataset by default for immediate out-of-the-box demonstration
small_data_path = os.path.join(os.path.dirname(__file__), "datasets", "small_dataset.json")
if os.path.exists(small_data_path):
    parcel_mgr.load_from_json(small_data_path)
    graph_mgr.load_from_json(small_data_path)


@app.route("/")
def index():
    """Renders the main dashboard page."""
    return render_template("index.html")


@app.route("/api/state", methods=["GET"])
def get_state():
    """Returns current system state including parcels, locations, roads, and active plan."""
    parcels = parcel_mgr.get_all_parcels()
    locations = graph_mgr.get_all_locations()
    roads = graph_mgr.get_all_roads()
    
    # Check if benchmark data exists
    benchmarks_path = os.path.join(os.path.dirname(__file__), "results", "benchmark_data.json")
    benchmark_data = None
    if os.path.exists(benchmarks_path):
        with open(benchmarks_path, "r", encoding="utf-8") as f:
            benchmark_data = json.load(f)
            
    return jsonify({
        "status": "success",
        "parcels": parcels,
        "locations": locations,
        "roads": roads,
        "benchmark_data": benchmark_data
    })


# ---------------- PARCEL ENDPOINTS ----------------
@app.route("/api/parcels/add", methods=["POST"])
def add_parcel():
    data = request.json or {}
    try:
        new_parcel = parcel_mgr.add_parcel(data)
        return jsonify({"status": "success", "parcel": new_parcel})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400


@app.route("/api/parcels/edit", methods=["POST"])
def edit_parcel():
    data = request.json or {}
    pid = data.get("parcel_id")
    if not pid:
        return jsonify({"status": "error", "message": "Missing parcel_id"}), 400
    updated = parcel_mgr.edit_parcel(pid, data)
    if updated:
        return jsonify({"status": "success", "parcel": updated})
    return jsonify({"status": "error", "message": "Parcel not found"}), 404


@app.route("/api/parcels/delete", methods=["POST"])
def delete_parcel():
    data = request.json or {}
    pid = data.get("parcel_id")
    if not pid:
        return jsonify({"status": "error", "message": "Missing parcel_id"}), 400
    if parcel_mgr.delete_parcel(pid):
        return jsonify({"status": "success", "deleted_id": pid})
    return jsonify({"status": "error", "message": "Parcel not found"}), 404


@app.route("/api/parcels/sort", methods=["POST"])
def sort_parcels():
    """Executes manual Merge Sort on parcels."""
    sorted_parcels, trace = parcel_mgr.get_sorted_parcels(record_trace=True)
    return jsonify({
        "status": "success",
        "algorithm": "Merge Sort",
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "sorted_parcels": sorted_parcels,
        "trace": trace
    })


# ---------------- KNAPSACK ENDPOINTS ----------------
@app.route("/api/knapsack/solve", methods=["POST"])
def solve_knapsack():
    """Runs 0/1 Knapsack Dynamic Programming on current or sorted parcels."""
    data = request.json or {}
    capacity = int(data.get("capacity", 25))
    use_sorted = bool(data.get("use_sorted", False))
    
    if use_sorted:
        parcels, _ = parcel_mgr.get_sorted_parcels(record_trace=False)
    else:
        parcels = parcel_mgr.get_all_parcels()
        
    result = knapsack_01_dp(parcels, capacity)
    return jsonify({
        "status": "success",
        "algorithm": "0/1 Knapsack DP",
        "time_complexity": "O(n * W)",
        "space_complexity": "O(n * W)",
        **result
    })


# ---------------- NETWORK ENDPOINTS ----------------
@app.route("/api/network/location/add", methods=["POST"])
def add_location():
    data = request.json or {}
    node_id = data.get("id")
    if not node_id:
        return jsonify({"status": "error", "message": "Missing location ID"}), 400
    graph_mgr.add_location(
        node_id=node_id,
        name=data.get("name", node_id),
        x=float(data.get("x", 400.0)),
        y=float(data.get("y", 300.0)),
        node_type=data.get("type", "customer")
    )
    return jsonify({"status": "success", "locations": graph_mgr.get_all_locations()})


@app.route("/api/network/location/delete", methods=["POST"])
def delete_location():
    data = request.json or {}
    node_id = data.get("id")
    if not node_id:
        return jsonify({"status": "error", "message": "Missing location ID"}), 400
    if graph_mgr.remove_location(node_id):
        return jsonify({
            "status": "success",
            "locations": graph_mgr.get_all_locations(),
            "roads": graph_mgr.get_all_roads()
        })
    return jsonify({"status": "error", "message": "Location not found"}), 404


@app.route("/api/network/road/add", methods=["POST"])
def add_road():
    data = request.json or {}
    u = data.get("from")
    v = data.get("to")
    dist = data.get("distance", 5.0)
    if not u or not v:
        return jsonify({"status": "error", "message": "Road must have 'from' and 'to' endpoints"}), 400
    graph_mgr.add_road(u, v, float(dist))
    return jsonify({"status": "success", "roads": graph_mgr.get_all_roads()})


@app.route("/api/network/road/delete", methods=["POST"])
def delete_road():
    data = request.json or {}
    u = data.get("from")
    v = data.get("to")
    if not u or not v:
        return jsonify({"status": "error", "message": "Road must have 'from' and 'to' endpoints"}), 400
    if graph_mgr.remove_road(u, v):
        return jsonify({"status": "success", "roads": graph_mgr.get_all_roads()})
    return jsonify({"status": "error", "message": "Road not found"}), 404


@app.route("/api/network/dijkstra", methods=["POST"])
def run_dijkstra():
    data = request.json or {}
    source = data.get("source", "Depot")
    target = data.get("target")
    result = graph_mgr.get_shortest_path_dijkstra(source, target)
    return jsonify({
        "status": "success",
        "algorithm": "Dijkstra's Algorithm (Min-Heap)",
        "time_complexity": "O((V + E) log V)",
        "space_complexity": "O(V + E)",
        **result
    })


# ---------------- ROUTE & TSP ENDPOINTS ----------------
@app.route("/api/route/tsp", methods=["POST"])
def run_tsp():
    data = request.json or {}
    depot = data.get("depot", "Depot")
    destinations = data.get("destinations")  # optional list
    adj_list = graph_mgr.get_adjacency_list()
    
    result = nearest_neighbor_tsp(adj_list, depot, destinations)
    return jsonify({
        "status": "success",
        "algorithm": "Nearest Neighbor TSP Heuristic",
        "time_complexity": "O(V^2)",
        "space_complexity": "O(V)",
        **result
    })


# ---------------- FULL INTEGRATED PLANNER ENDPOINT ----------------
@app.route("/api/plan/full", methods=["POST"])
def run_full_plan():
    """Runs the entire end-to-end multi-algorithm pipeline."""
    data = request.json or {}
    capacity = int(data.get("capacity", 25))
    depot = str(data.get("depot", "Depot"))
    
    full_plan = planner.generate_full_delivery_plan(capacity, depot)
    return jsonify({
        "status": "success",
        "plan": full_plan
    })


# ---------------- DATASET & BENCHMARK ENDPOINTS ----------------
@app.route("/api/dataset/load", methods=["POST"])
def load_dataset():
    data = request.json or {}
    name = data.get("name", "small")
    file_map = {
        "small": "small_dataset.json",
        "medium": "medium_dataset.json",
        "large": "large_dataset.json"
    }
    filename = file_map.get(name, "small_dataset.json")
    path = os.path.join(os.path.dirname(__file__), "datasets", filename)
    if not os.path.exists(path):
        return jsonify({"status": "error", "message": f"Dataset file {filename} not found"}), 404
        
    parcel_mgr.clear()
    graph_mgr.clear()
    p_count = parcel_mgr.load_from_json(path)
    graph_mgr.load_from_json(path)
    
    return jsonify({
        "status": "success",
        "loaded": name,
        "parcels_count": p_count,
        "locations_count": len(graph_mgr.get_all_locations()),
        "roads_count": len(graph_mgr.get_all_roads())
    })


@app.route("/api/dataset/generate", methods=["POST"])
def generate_custom_dataset():
    data = request.json or {}
    num_p = int(data.get("parcels", 15))
    num_l = int(data.get("locations", 7))
    seed = int(data.get("seed", 42))
    
    new_data = generate_dataset(num_parcels=num_p, num_locations=num_l, seed=seed)
    
    parcel_mgr.clear()
    graph_mgr.clear()
    for p in new_data["parcels"]:
        parcel_mgr.add_parcel(p)
    for loc in new_data["locations"]:
        graph_mgr.add_location(loc["id"], loc["name"], loc["x"], loc["y"], loc["type"])
    for r in new_data["roads"]:
        graph_mgr.add_road(r["from"], r["to"], r["distance"])
        
    return jsonify({
        "status": "success",
        "message": f"Generated and loaded dataset with {num_p} parcels and {num_l} locations."
    })


@app.route("/api/benchmark/run", methods=["POST"])
def run_benchmarks_api():
    """Triggers actual live benchmark execution and chart regeneration."""
    data = request.json or {}
    iterations = int(data.get("iterations", 3))
    results = execute_all_benchmarks(iterations=iterations)
    return jsonify({"status": "success", "benchmark_data": results})


@app.route("/results/charts/<path:filename>")
def serve_chart(filename):
    """Serves generated Matplotlib charts."""
    charts_dir = os.path.join(os.path.dirname(__file__), "results", "charts")
    return send_from_directory(charts_dir, filename)


if __name__ == "__main__":
    print("=" * 60)
    print("Mini-Courier Planner - K.R. Mangalam University DAA Capstone")
    print("Server running at: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host="127.0.0.1", port=5000, debug=False)
