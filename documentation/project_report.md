# ACADEMIC CAPSTONE PROJECT REPORT

# MINI-COURIER PLANNER
### An Algorithmic Logistics Optimization Framework

**Course:** Design & Analysis of Algorithms (DAA)  
**Institution:** K.R. Mangalam University  
**Degree:** Bachelor of Technology (B.Tech) in Computer Science & Engineering  
**Academic Year:** 2026-2027  

---

## TABLE OF CONTENTS
1. Abstract
2. Introduction & Background
3. Problem Statement
4. System Objectives
5. System Architecture & Component Design
6. Algorithmic Formulation & Design Paradigms
   - 6.1 Module 1: Parcel Prioritization (Divide & Conquer Merge Sort)
   - 6.2 Module 2: Vehicle Packing Optimization (0/1 Knapsack Dynamic Programming)
   - 6.3 Module 3: Shortest Path Routing (Dijkstra's Min-Heap Algorithm)
   - 6.4 Module 4: Route Optimization (Nearest Neighbor TSP Approximation)
7. Implementation Details
8. User Interface & Dashboard Architecture
9. Actual Application Screenshots
10. Test Methodology & Edge Case Validation
11. Empirical Performance Benchmarking & Analysis
12. Results & Critical Discussion
13. Limitations & Constraints
14. Future Scope
15. Conclusion & Academic Reflection
16. References

---

## 1. ABSTRACT

Modern logistics and parcel delivery enterprises encounter complex combinatorial optimization challenges on a daily basis: ordering incoming packages under strict delivery deadlines, selecting the highest-value payload respecting vehicle weight capacities, navigating complex road topologies, and sequencing customer delivery visits to minimize vehicle fuel consumption and transit time. 

This Capstone Project, titled **Mini-Courier Planner**, presents an end-to-end algorithmic system built from scratch in Python for K.R. Mangalam University. The platform synthesizes four foundational Computer Science paradigms:
1. **Divide and Conquer** via a manual, stable **Merge Sort** ($O(n \log n)$) to prioritize packages by urgency and deadline.
2. **Dynamic Programming** via **0/1 Knapsack Tabulation** ($O(n \cdot W)$) to maximize courier revenue within strict payload constraints.
3. **Greedy Graph Traversal** via **Dijkstra's Algorithm** with an optimized Min-Heap ($O((V + E) \log V)$) to calculate shortest paths and intermediate road detours.
4. **Heuristic Approximation** via **Nearest Neighbor TSP** ($O(V^2)$) to compute efficient delivery circuits starting and ending at the central depot.

The system integrates a modular Python backend, an interactive terminal demonstration tool, and a modern responsive web dashboard with live SVG canvas network rendering. Empirical benchmarks across input scales from 10 to 1,000 parcels confirm that the manual implementations strictly follow theoretical asymptotic bounds.

---

## 2. INTRODUCTION & BACKGROUND

Courier and last-mile delivery operations are critical pillars of modern commerce. Courier dispatch centers receive thousands of parcels differing in weight, value, customer priority level, and delivery time windows. Simultaneously, delivery vans have finite load capacities, and drivers face dense urban road networks where congestion and distance dictate operational costs.

In academic computer science, these real-world challenges map directly to classic problems studied in the **Design and Analysis of Algorithms (DAA)** curriculum:
- Parcel ranking maps to multi-criteria sorting.
- Container packing maps to the 0/1 Knapsack problem.
- Road distance navigation maps to the Single-Source Shortest Path (SSSP) problem.
- Multi-stop tour planning maps to the Traveling Salesperson Problem (TSP).

Rather than relying on third-party black-box solvers, **Mini-Courier Planner** implements every algorithmic core manually from foundational principles, enabling rigorous code-tracing, state inspection, and educational defense during university viva examinations.

---

## 3. PROBLEM STATEMENT

Given:
1. A stream of incoming parcels $P = \{p_1, p_2, \dots, p_n\}$, where each parcel $p_i$ is defined by a 7-tuple:
   $$\langle \text{ID}, \text{Customer}, \text{Destination}, \text{Weight } w_i, \text{Deadline } d_i, \text{Priority } r_i, \text{Value } v_i \rangle$$
2. A delivery road network modeled as an undirected weighted graph $G = (V, E, \omega)$, where $V$ represents delivery locations (including a designated Depot $s \in V$), $E$ represents bidirectional roads, and $\omega: E \to \mathbb{R}^+$ represents road distances in kilometers.
3. A delivery vehicle with maximum gross weight capacity $W \in \mathbb{Z}^+$.

The system must determine:
1. An ordered priority sequence of parcels where high-priority and early-deadline parcels are served first.
2. A subset $S \subseteq P$ such that $\sum_{p_i \in S} w_i \le W$ while maximizing total delivery value $\sum_{p_i \in S} v_i$.
3. The shortest driving path from the depot to any customer location, correctly resolving unreachable destinations.
4. A closed Hamiltonian-style delivery circuit starting at Depot $s$, visiting all distinct destination hubs of the packed parcels $D = \{\text{dest}(p) \mid p \in S\}$, and returning to $s$, minimizing total travel distance.

---

## 4. SYSTEM OBJECTIVES

- **Educational Transparency:** Every algorithm must be implemented manually in Python without external optimization packages (`scipy.optimize`, `ortools`, `networkx`).
- **Correctness & Mathematical Rigor:** Maintain guaranteed optimality for sorting ($O(n \log n)$), 0/1 Knapsack ($O(n \cdot W)$), and shortest paths ($O((V + E) \log V)$), and provide clear theoretical justification for the TSP approximation heuristic ($O(V^2)$).
- **Interactive Full-Stack Architecture:** Connect the Python algorithmic core to a modern web interface with responsive sidebar navigation, SVG network rendering, and real-time state visualization.
- **Empirical Validation:** Benchmark actual execution runtimes using `time.perf_counter()` over input sizes of 10, 100, 500, and 1,000 parcels, generating professional Matplotlib charts.
- **Viva Readiness:** Provide detailed code traces, state tables, pseudocode, and a curated question-and-answer repository for university defense.

---

## 5. SYSTEM ARCHITECTURE & COMPONENT DESIGN

The system follows a clean, decoupled 3-tier architecture:

```
+-------------------------------------------------------------------------+
|                         PRESENTATION TIER                               |
|   Web Dashboard (HTML5 / CSS3 / ES6 JS / SVG)  |  CLI Terminal Viva Tool|
+-------------------------------------------------------------------------+
                                    │ HTTP / JSON / CLI calls
+-------------------------------------------------------------------------+
|                         CONTROLLER & CORE TIER                          |
|    Flask REST API (app.py)  |  CourierPlanner Coordinator (courier.py)   |
|    ParcelManager (CRUD & Sort) | GraphManager (Topology & Adjacency)    |
+-------------------------------------------------------------------------+
                                    │
+-------------------------------------------------------------------------+
|                         ALGORITHM ENGINE TIER                           |
|  Merge Sort  |  0/1 Knapsack DP  |  Dijkstra Min-Heap  |  Nearest Neighbor|
+-------------------------------------------------------------------------+
                                    │
+-------------------------------------------------------------------------+
|                         PERSISTENCE & ASSETS                            |
|     JSON Datasets (Small/Med/Large)  |  Benchmark Charts (.png)         |
+-------------------------------------------------------------------------+
```

---

## 6. ALGORITHMIC FORMULATION & DESIGN PARADIGMS

### 6.1 Module 1: Parcel Prioritization (Merge Sort)
- **Paradigm:** Divide and Conquer.
- **Comparator:** Multi-tiered stable comparison:
  1. Priority level $r_i$ (descending, priority 5 > priority 1).
  2. Deadline $d_i$ (ascending, earlier hour first).
  3. Stable ID tie-breaker.
- **Recurrence:** $T(n) = 2T(n/2) + \Theta(n)$.
- **Time Complexity:** $\Theta(n \log n)$ in best, average, and worst cases.
- **Space Complexity:** $O(n)$ auxiliary memory for merge sub-arrays.

### 6.2 Module 2: Vehicle Packing Optimization (0/1 Knapsack)
- **Paradigm:** Bottom-Up Tabulation Dynamic Programming.
- **DP State:** Let $dp[i][w]$ be the maximum value obtainable using a subset of the first $i$ parcels with weight budget $w$.
- **Recurrence Relation:**
  $$dp[i][w] = \begin{cases} 
  dp[i-1][w] & \text{if } w_i > w \\ 
  \max(dp[i-1][w], v_i + dp[i-1][w - w_i]) & \text{if } w_i \le w 
  \end{cases}$$
- **Backtracking:** Starting from $(n, W)$, if $dp[i][w] \ne dp[i-1][w]$, item $i-1$ was selected; we record it, subtract $w_i$ from $w$, and decrement $i$.
- **Time Complexity:** $O(n \cdot W)$ (pseudo-polynomial).
- **Space Complexity:** $O(n \cdot W)$ for the full 2D table.

### 6.3 Module 3: Shortest Path Routing (Dijkstra's Algorithm)
- **Paradigm:** Greedy with Min-Heap Priority Queue.
- **Data Structures:** Adjacency list `dict[str, list[tuple[str, float]]]`, distances map, predecessors map, and Python's `heapq` priority queue storing `(tentative_dist, vertex)`.
- **Relaxation Condition:**
  $$\text{If } \text{dist}[u] + \omega(u, v) < \text{dist}[v] \implies \text{dist}[v] \leftarrow \text{dist}[u] + \omega(u, v), \quad \text{pred}[v] \leftarrow u$$
- **Time Complexity:** $O((V + E) \log V)$.
- **Space Complexity:** $O(V + E)$.

### 6.4 Module 4: Route Optimization (Nearest Neighbor TSP)
- **Paradigm:** Greedy Approximation Heuristic.
- **Shortest Path Detour Integration:** If two locations $u$ and $v$ do not share a direct road edge, the shortest-path distance and intermediate path vertices computed via Dijkstra are utilized.
- **Procedure:**
  1. Initialize tour with Depot: $T = [s]$, current node $c = s$, unvisited set $U = D$.
  2. While $U \ne \emptyset$: select $u^* = \arg\min_{v \in U} \text{dist}(c, v)$. Append intermediate path to $u^*$, remove $u^*$ from $U$, update $c = u^*$.
  3. Traverse back from $c$ to Depot $s$.
- **Time Complexity:** $O(V^2)$ for nearest-neighbor selection using the precomputed distance matrix.
- **Space Complexity:** $O(V)$.

---

## 7. IMPLEMENTATION DETAILS

- **Zero External Optimization Dependencies:** Pure Python standard library implementation.
- **Modular Directory Layout:** Strict separation between `algorithms/`, `core/`, `datasets/`, `benchmarks/`, `templates/`, `static/`, and `tests/`.
- **Defensive Engineering:** Explicit handling of null inputs, disconnected subgraphs, capacity equal to zero, and non-integer payload edge cases.
- **REST API Endpoints:** Clean Flask JSON endpoints (`/api/parcels/sort`, `/api/knapsack/solve`, `/api/network/dijkstra`, `/api/route/tsp`, `/api/plan/full`, `/api/benchmark/run`).

---

## 8. USER INTERFACE & DASHBOARD ARCHITECTURE

The web dashboard is styled with a premium logistics management palette:
- **Backgrounds:** Clean slate `#f8fafc` and pure white `#ffffff`.
- **Primary Navy:** `#1e3a8a` / `#0f172a` providing high contrast and academic gravitas.
- **Accent Cyan:** `#0ea5e9` for active highlights and dynamic SVG route paths.
- **Interactive SVG Engine:** Dynamically renders node vertices, labeled road edges, and animated dashed directional route arrows without external chart or canvas libraries.
- **Dedicated Algorithm Learning Center:** Houses structured pseudocode, complexity cards, and an interactive 40+ question accordion for viva defense.

---

## 9. ACTUAL APPLICATION SCREENSHOTS

All screenshots below were captured directly from the live application running in headless Chrome:

### 9.1 Dashboard Overview
![Dashboard Overview](screenshots/01_dashboard_overview.png)
*Figure 1: High-level overview displaying real-time parcel queue, vehicle payload utilization bar, network metrics, and active TSP circuit.*

### 9.2 Parcel Management & Merge Sort Prioritization
![Parcel Prioritization](screenshots/02_parcel_prioritization.png)
*Figure 2: Parcel management interface showcasing Merge Sort prioritization by priority and deadline, along with divide-and-conquer trace logs.*

### 9.3 0/1 Knapsack Packing Optimization
![Knapsack Packing](screenshots/03_knapsack_packing.png)
*Figure 3: Knapsack packing dashboard displaying selected vs. rejected parcels, full dynamic programming table $dp[i][w]$, and step-by-step backtracking trace.*

### 9.4 Delivery Network Graph & Dijkstra Routing
![Dijkstra Shortest Path](screenshots/04_dijkstra_shortest_path.png)
*Figure 4: Interactive delivery road network showing Dijkstra shortest-path calculations and edge relaxation history.*

### 9.5 Nearest Neighbor TSP Route Planner
![TSP Route Optimization](screenshots/05_tsp_route_optimization.png)
*Figure 5: TSP route planner visualizing the complete depot-to-depot tour with turn-by-turn journey segments and Dijkstra detour fallbacks.*

### 9.6 Performance Analysis & Empirical Charts
![Performance Charts](screenshots/06_performance_charts.png)
*Figure 6: Empirical performance benchmark tables and generated Matplotlib runtime comparison charts across four input scales.*

### 9.7 Algorithm Learning Center & Viva Defense
![Learning Center](screenshots/07_learning_center_viva.png)
*Figure 7: University Viva Learning Center featuring theoretical principles, pseudocode, Master Theorem breakdowns, and 40+ curated defense questions.*

---

## 10. TEST METHODOLOGY & EDGE CASE VALIDATION

The system underwent unit testing covering 23 distinct test cases:

```
test_duplicate_priority_and_deadline_stability (TestMergeSort) ... ok
test_empty_list (TestMergeSort) ... ok
test_equal_priority_earlier_deadline_first (TestMergeSort) ... ok
test_priority_ordering (TestMergeSort) ... ok
test_reverse_sorted_input (TestMergeSort) ... ok
test_single_element (TestMergeSort) ... ok
test_trace_generation (TestMergeSort) ... ok
test_backtracking_and_dp_table (TestKnapsackDP) ... ok
test_capacity_exceeding_all_items (TestKnapsackDP) ... ok
test_capacity_smaller_than_all_items (TestKnapsackDP) ... ok
test_empty_parcels (TestKnapsackDP) ... ok
test_known_optimal_solution (TestKnapsackDP) ... ok
test_zero_capacity (TestKnapsackDP) ... ok
test_all_pairs_dijkstra (TestDijkstra) ... ok
test_disconnected_graph (TestDijkstra) ... ok
test_path_reconstruction (TestDijkstra) ... ok
test_shortest_path_distance (TestDijkstra) ... ok
test_source_equals_target (TestDijkstra) ... ok
test_empty_delivery_locations (TestNearestNeighborTSP) ... ok
test_segment_distances_sum_to_total (TestNearestNeighborTSP) ... ok
test_subset_delivery_locations (TestNearestNeighborTSP) ... ok
test_tour_starts_and_ends_at_depot (TestNearestNeighborTSP) ... ok
test_visits_all_required_nodes (TestNearestNeighborTSP) ... ok

Ran 23 tests in 0.002s -- ALL 23 TESTS PASSED (0 Failures, 0 Errors)
```

---

## 11. EMPIRICAL PERFORMANCE BENCHMARKING & ANALYSIS

Benchmarks were recorded using Python's high-resolution `time.perf_counter()`, executing 5 iterations per configuration:

### Measured Execution Times
| Scale | Parcels ($n$) | Locations ($V$) | Edges ($E$) | Merge Sort (ms) | 0/1 Knapsack (ms) | Dijkstra (ms) | NN TSP (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Scale 1** | 10 | 5 | 7 | 0.0352 | 0.1694 | 0.0087 | 0.0544 |
| **Scale 2** | 100 | 20 | 33 | 0.3131 | 1.9732 | 0.0285 | 0.8212 |
| **Scale 3** | 500 | 50 | 87 | 2.2232 | 13.2718 | 0.0720 | 5.3288 |
| **Scale 4** | 1,000 | 100 | 178 | 4.4049 | 30.5708 | 0.1317 | 25.2455 |

### Runtime Analysis Charts

#### Combined Comparative Scaling
![Comparative Chart](../results/charts/algorithm_comparison.png)

#### Merge Sort Scaling
![Merge Sort Chart](../results/charts/merge_sort_runtime.png)

#### 0/1 Knapsack Scaling
![Knapsack Chart](../results/charts/knapsack_runtime.png)

#### Dijkstra Scaling
![Dijkstra Chart](../results/charts/dijkstra_runtime.png)

#### Nearest Neighbor TSP Scaling
![TSP Chart](../results/charts/nearest_neighbor_runtime.png)

---

## 12. RESULTS & CRITICAL DISCUSSION

1. **Merge Sort:** Confirmed strict $O(n \log n)$ scaling. For $n = 1000$, execution required only 4.40 ms. The divide-and-conquer strategy demonstrated stable sorting, guaranteeing high-priority urgent parcels are prioritized without perturbing arrival ties.
2. **0/1 Knapsack DP:** Exhibited pseudo-polynomial time $O(n \cdot W)$. For $n = 1000, W = 100$, the table required $100,000$ state evaluations, completed in 30.57 ms. Backtracking verified exact optimal value recovery.
3. **Dijkstra's Algorithm:** Min-heap implementation delivered sub-millisecond query times ($0.13$ ms for $|V| = 100$), confirming that logarithmic heap extractions prevent unnecessary edge traversals.
4. **Nearest Neighbor TSP:** Showed quadratic scaling $O(V^2)$, taking $25.25$ ms for $100$ locations. The integration of all-pairs Dijkstra fallbacks ensured that disconnected direct roads were bypassed via shortest-path hops.

---

## 13. LIMITATIONS & CONSTRAINTS

- **Integer Weights in Knapsack:** DP tabulation requires non-negative integer capacity and parcel weights. Floating-point weights require pre-scaling.
- **TSP Approximation Bounds:** Nearest Neighbor is greedy and does not guarantee the global optimal TSP tour. On non-metric graphs, the approximation factor can degrade significantly.
- **Static Graph Topology:** Road distances are modeled statically without real-time dynamic traffic fluctuations.

---

## 14. FUTURE SCOPE

- **2-Opt and 3-Opt Local Search:** Post-process the Nearest Neighbor route to untangle crossover edges and reduce total tour distance.
- **Vehicle Routing Problem with Time Windows (VRPTW):** Incorporate customer availability intervals into the routing cost function.
- **Multi-Vehicle Fleet Dispatching:** Extend 0/1 Knapsack to Multiple Knapsack or Bin Packing to schedule multiple delivery vans simultaneously.

---

## 15. CONCLUSION & ACADEMIC REFLECTION

The **Mini-Courier Planner** project successfully demonstrates how fundamental algorithmic paradigms can be synthesized into a cohesive, production-grade logistics management platform. By implementing and evaluating Merge Sort, 0/1 Knapsack Dynamic Programming, Dijkstra's Algorithm, and Nearest Neighbor TSP manually, the project bridges the gap between theoretical classroom computer science and practical software architecture. The platform serves as a complete, verifiable submission for the Design & Analysis of Algorithms Capstone at **K.R. Mangalam University**.

---

## 16. REFERENCES
1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.
2. Kleinberg, J., & Tardos, É. (2006). *Algorithm Design*. Pearson.
3. Applegate, D. L., Bixby, R. E., Chvátal, V., & Cook, W. J. (2006). *The Traveling Salesman Problem: A Computational Study*. Princeton University Press.
4. Python Software Foundation. (2026). *Python 3 Standard Library Documentation: `heapq`, `time`, `unittest`*.
