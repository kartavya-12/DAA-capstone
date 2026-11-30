# Mini-Courier Planner: Intelligent Algorithmic Logistics System
## Design & Analysis of Algorithms (DAA) Capstone Project
**Institution:** K.R. Mangalam University  
**Department:** Computer Science & Engineering (B.Tech CSE)  
**Academic Course:** Design & Analysis of Algorithms (DAA)  

---

## 1. Project Introduction

**Mini-Courier Planner** is a full-stack, algorithm-driven logistics optimization platform developed to solve the complex computational challenges faced by modern urban courier dispatch systems. The project translates classical computer science paradigms—**Divide and Conquer**, **Dynamic Programming**, **Greedy Shortest-Path Search**, and **Heuristic NP-Hard Approximations**—into a unified, fully working end-to-end software application.

Every algorithm in this project has been **manually implemented in pure Python from first principles** without relying on external black-box optimization libraries. This ensures complete transparency, mathematical rigor, and direct suitability for university viva examination and defense.

```
+-----------------------------------------------------------------------------------+
|                            MINI-COURIER PIPELINE                                  |
|                                                                                   |
|  [Parcels Queue]  ──►  [Merge Sort]          ──► Prioritized Parcel Queue         |
|                        O(n log n)                                                 |
|                                                                                   |
|  [Payload Limit]  ──►  [0/1 Knapsack DP]     ──► Optimal Vehicle Packing Plan     |
|                        O(n * W)                                                   |
|                                                                                   |
|  [Road Network]   ──►  [Dijkstra's Min-Heap] ──► Shortest Paths & Detour Matrix   |
|                        O((V + E) log V)                                           |
|                                                                                   |
|  [Delivery Hubs]  ──►  [Nearest Neighbor]    ──► Depot-to-Depot Delivery Tour     |
|                        O(V^2)                                                     |
+-----------------------------------------------------------------------------------+
```

---

## 2. Key Objectives & Modules

| Module | Core Problem | Algorithm Paradigm | Algorithm Applied | Time Complexity | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Module 1** | Parcel Prioritization | Divide and Conquer | **Manual Merge Sort** | $O(n \log n)$ | $O(n)$ |
| **Module 2** | Vehicle Payload Packing | Dynamic Programming | **0/1 Knapsack (Tabulation)** | $O(n \times W)$ | $O(n \times W)$ |
| **Module 3** | Road Shortest Paths | Greedy Graph Traversal | **Dijkstra with Min-Heap** | $O((V + E) \log V)$ | $O(V + E)$ |
| **Module 4** | Route Optimization | Approximation Heuristic | **Nearest Neighbor TSP** | $O(V^2)$ | $O(V)$ |
| **Module 5** | Performance Benchmarking | Empirical Measurement | **`time.perf_counter()` + Matplotlib** | Multi-Scale Analysis | Real-time Charts |

---

## 3. Technology Stack

- **Backend / Algorithmic Core:** Python 3.10+
  - Standard libraries (`heapq`, `math`, `time`, `json`, `os`, `sys`, `unittest`)
  - `Flask` for REST API endpoints and web server
  - `matplotlib` (headless `Agg` backend) for high-resolution empirical runtime charts
  - `numpy` for numerical processing
- **Frontend Dashboard:**
  - Semantic HTML5 with responsive mobile-ready layout
  - Clean CSS3 logistics theme (Navy Blue `#0f172a` & Cyan `#0ea5e9` design system)
  - Pure Vanilla JavaScript (ES6+) with zero bloated UI dependencies
  - Dynamic SVG Graph Canvas engine for interactive delivery road maps
- **Datasets:** JSON format supporting Small (10P/5L), Medium (100P/20L), and Large (500P/50L) delivery networks, plus a dynamic seed-based random dataset generator.

---

## 4. Repository Structure

```
Mini-Courier-Planner/
│
├── app.py                         # Flask Web Server & REST API
├── main.py                        # Interactive Terminal Viva Demonstration App
├── requirements.txt               # Project Dependencies (Flask, Matplotlib, NumPy)
├── run.bat                        # Windows 1-Click Web Dashboard Launcher
├── run_cli.bat                    # Windows 1-Click CLI Viva Tool Launcher
├── README.md                      # Primary Project Documentation
│
├── algorithms/                    # Pure Manual Algorithm Implementations
│   ├── __init__.py
│   ├── merge_sort.py              # Divide & Conquer Merge Sort
│   ├── knapsack.py                # 0/1 Knapsack Tabulation DP & Backtracking
│   ├── dijkstra.py                # Dijkstra's Algorithm with heapq Min-Heap
│   └── nearest_neighbor.py        # Nearest Neighbor TSP with Dijkstra Fallback
│
├── core/                          # Domain Managers & Planner Pipeline
│   ├── __init__.py
│   ├── parcel_manager.py          # Parcel CRUD, Validation & Prioritization
│   ├── graph_manager.py           # Road Graph, Adjacency Lists, Coordinates
│   └── courier_planner.py         # End-to-End Multistage Optimizer
│
├── datasets/                      # Standard Benchmark & Demo Datasets
│   ├── dataset_generator.py       # Deterministic Dataset Generator
│   ├── small_dataset.json         # 10 parcels, 5 locations (Viva Demo)
│   ├── medium_dataset.json        # 100 parcels, 20 locations
│   └── large_dataset.json         # 500 parcels, 50 locations
│
├── benchmarks/                    # Empirical Performance Testing Suite
│   ├── benchmark.py               # Benchmark runner across 4 scales
│   └── results.py                 # Terminal results formatter
│
├── results/                       # Empirical Measurements & Visual Assets
│   ├── benchmark_data.json        # Recorded execution timings
│   └── charts/                    # Generated Matplotlib High-Res PNG Charts
│       ├── algorithm_comparison.png
│       ├── merge_sort_runtime.png
│       ├── knapsack_runtime.png
│       ├── dijkstra_runtime.png
│       └── nearest_neighbor_runtime.png
│
├── templates/
│   └── index.html                 # Complete 7-View Logistics Web Dashboard
│
├── static/
│   ├── css/
│   │   └── style.css              # Premium Navy & Cyan Logistics Theme
│   └── js/
│       └── script.js              # State Controller, SVG Engine, Viva Accordion
│
├── tests/                         # Unit Test Suite
│   ├── __init__.py
│   ├── test_sorting.py            # Merge Sort edge cases & stability
│   ├── test_knapsack.py           # DP capacity edge cases & optimality
│   ├── test_dijkstra.py           # Shortest paths & disconnected graphs
│   ├── test_tsp.py                # Circuit closure & segment distance
│   └── run_all_tests.py           # Master Unit Test Runner
│
├── tools/
│   └── capture_screenshots.py     # Headless Chrome Automated Screen Grabber
│
└── documentation/                 # University Submission Deliverables
    ├── project_report.md          # Comprehensive Academic Capstone Report
    ├── algorithm_analysis.md      # Mathematical Complexity & Recurrences
    ├── test_cases.md              # Test Input/Output Matrix & Verification
    ├── viva_questions.md          # 40+ Curated Viva Examination Q&A
    └── screenshots/               # Actual Verified Application Screenshots
        ├── 01_dashboard_overview.png
        ├── 02_parcel_prioritization.png
        ├── 03_knapsack_packing.png
        ├── 04_dijkstra_shortest_path.png
        ├── 05_tsp_route_optimization.png
        ├── 06_performance_charts.png
        └── 07_learning_center_viva.png
```

---

## 5. Installation & Execution Guide

### Prerequisites
- Python 3.8 or higher installed on Windows/Linux/macOS.

### Step 1: Install Dependencies
Open your command terminal (PowerShell or Command Prompt) in the project workspace:
```bash
pip install -r requirements.txt
```

### Step 2: Launch the Web Dashboard
Execute:
```bash
python app.py
```
*Or simply double-click `run.bat` on Windows.*

Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

### Step 3: Launch the Interactive CLI Viva Tool
For a terminal-based demonstration during your university viva:
```bash
python main.py
```
*Or run automated non-interactive demonstration mode:*
```bash
python main.py --demo
```

### Step 4: Run Unit Tests
Execute the comprehensive test suite verifying 23 edge cases:
```bash
python tests/run_all_tests.py
```

### Step 5: Execute Performance Benchmarks
To measure empirical execution times across scales and regenerate runtime charts:
```bash
python benchmarks/benchmark.py
```

---

## 6. Empirical Performance Benchmark Summary

Measured using Python's `time.perf_counter()` over 5 iterations per scale:

| Scale | Parcels ($n$) | Locations ($V$) | Merge Sort $O(n \log n)$ | 0/1 Knapsack $O(n \cdot W)$ | Dijkstra $O((V+E)\log V)$ | NN TSP $O(V^2)$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Scale 1 (Small)** | 10 | 5 | **0.0352 ms** | **0.1694 ms** | **0.0087 ms** | **0.0544 ms** |
| **Scale 2 (Medium)** | 100 | 20 | **0.3131 ms** | **1.9732 ms** | **0.0285 ms** | **0.8212 ms** |
| **Scale 3 (Large)** | 500 | 50 | **2.2232 ms** | **13.2718 ms** | **0.0720 ms** | **5.3288 ms** |
| **Scale 4 (Stress)** | 1000 | 100 | **4.4049 ms** | **30.5708 ms** | **0.1317 ms** | **25.2455 ms** |

---

## 7. Submission Documentation Links

- **[Project Report](documentation/project_report.md)**: Full academic capstone thesis document.
- **[Algorithm Analysis](documentation/algorithm_analysis.md)**: Mathematical proofs, pseudocode, recurrence relations, Master Theorem.
- **[Test Cases Matrix](documentation/test_cases.md)**: Comprehensive edge-case validation logs.
- **[Viva Examination Prep](documentation/viva_questions.md)**: 40+ curated viva defense questions and answers.

---

## 8. Academic Declaration

This project was developed for the **Design & Analysis of Algorithms Capstone Assignment** at **K.R. Mangalam University**. All algorithm implementations, dynamic programming state transitions, graph representations, heap priority queues, and heuristic approximation routines were created manually for educational transparency and academic demonstration.
