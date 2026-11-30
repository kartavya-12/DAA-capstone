# 40+ DAA VIVA EXAMINATION QUESTIONS & ANSWERS
## Comprehensive Viva Voce Preparation Guide for Mini-Courier Planner
**Course:** Design & Analysis of Algorithms (DAA)  
**Institution:** K.R. Mangalam University  
**Department:** Computer Science & Engineering (B.Tech CSE)  

---

### SECTION 1: GENERAL SYSTEM & LOGISTICS ARCHITECTURE

#### Q1. What is the core problem that Mini-Courier Planner solves?
**Answer:**  
Mini-Courier Planner automates urban last-mile courier logistics by solving four fundamental algorithmic subproblems:
1. Ordering incoming packages by urgency and deadline (**Parcel Prioritization**).
2. Selecting which packages to load onto a weight-limited delivery vehicle to maximize profit (**Optimal Vehicle Packing**).
3. Finding the shortest driving distance between any two locations on a road network (**Shortest Path Routing**).
4. Finding the most efficient driving sequence to visit all customer destinations and return to the depot (**Delivery Tour Optimization**).

#### Q2. Which algorithmic paradigms are implemented in this project?
**Answer:**  
The project implements four core paradigms:
1. **Divide and Conquer:** Merge Sort (Parcel Prioritization).
2. **Dynamic Programming:** 0/1 Knapsack Tabulation (Packing Optimization).
3. **Greedy Graph Search:** Dijkstra's Algorithm with Min-Heap (Shortest Path Routing).
4. **Heuristic Approximation:** Nearest Neighbor Heuristic (Traveling Salesperson Problem).

#### Q3. Did you use any external optimization packages like OR-Tools or SciPy?
**Answer:**  
No. Every single algorithm was implemented manually in pure Python from first principles. Python's standard libraries (`heapq`, `math`, `time`) were used solely for basic data structures and high-resolution timing to ensure that every line of logic can be explained and defended during the viva.

---

### SECTION 2: MODULE 1 — MERGE SORT (PARCEL PRIORITIZATION)

#### Q4. Why did you choose Merge Sort over QuickSort or Bubble Sort?
**Answer:**  
- **Guaranteed $O(n \log n)$ Worst-Case:** QuickSort degrades to $O(n^2)$ when the pivot selection is unbalanced (e.g. on already-sorted or duplicate inputs). Merge Sort guarantees $O(n \log n)$ time in all cases.
- **Stability:** Merge Sort is inherently stable. If two parcels have identical priority and deadline, Merge Sort preserves their original relative order (e.g. arrival order). QuickSort and HeapSort are not stable by default.

#### Q5. What is the recurrence relation for Merge Sort, and how do you solve it?
**Answer:**  
The recurrence relation is:
$$T(n) = 2T(n/2) + \Theta(n)$$
We solve this using **Case 2 of the Master Theorem**:
For $T(n) = aT(n/b) + f(n)$, here $a = 2$, $b = 2$, and $f(n) = \Theta(n)$.
The critical exponent is $n^{\log_b a} = n^{\log_2 2} = n^1 = n$.
Since $f(n) = \Theta(n^{\log_b a}) = \Theta(n)$, Master Theorem Case 2 applies:
$$T(n) = \Theta(n^{\log_b a} \log n) = \Theta(n \log n)$$

#### Q6. What is the space complexity of Merge Sort, and why?
**Answer:**  
Merge Sort has an auxiliary space complexity of $O(n)$. During the `merge()` step, elements from the left and right halves are copied into temporary sub-arrays before being merged back in sorted order. The recursion call stack uses $O(\log n)$ memory. Thus, total auxiliary space is $O(n)$.

#### Q7. Can you trace how your parcel comparison function works?
**Answer:**  
Given two parcel dictionaries $p_1$ and $p_2$:
1. We first compare their `priority` values (higher number = higher urgency, e.g. 5 is critical, 1 is standard). If $p_1.\text{priority} > p_2.\text{priority}$, $p_1$ comes before $p_2$.
2. If priorities are equal, we compare their `deadline` values (earlier hour = more urgent, e.g. 10:00 AM comes before 3:00 PM). If $p_1.\text{deadline} < p_2.\text{deadline}$, $p_1$ comes first.
3. If both priority and deadline are identical, the parcel ID is used as a deterministic tie-breaker to guarantee stability.

#### Q8. What is the best-case time complexity of Merge Sort?
**Answer:**  
The best-case time complexity of standard Merge Sort is still $\Omega(n \log n)$ because the algorithm divides the array down to single elements and merges them regardless of whether the initial array was already sorted.

---

### SECTION 3: MODULE 2 — 0/1 KNAPSACK DYNAMIC PROGRAMMING

#### Q9. Why can't we use a Greedy approach for the 0/1 Knapsack problem?
**Answer:**  
In the 0/1 Knapsack problem, parcels are indivisible—you must take a whole package or leave it. If we greedily take items with the highest value-to-weight ratio ($v_i / w_i$), we may leave empty vehicle capacity that could have accommodated a combination of slightly lower-ratio items with a higher combined total value. Greedy works for **Fractional Knapsack**, but fails for **0/1 Knapsack**.

#### Q10. What are the two necessary properties required to apply Dynamic Programming?
**Answer:**  
1. **Optimal Substructure:** An optimal solution to the overall problem contains within it optimal solutions to its subproblems.
2. **Overlapping Subproblems:** The same subproblems are solved repeatedly during recursive evaluation, meaning solutions can be cached in a table rather than recomputed.

#### Q11. What is the DP state definition in your knapsack implementation?
**Answer:**  
$dp[i][w]$ represents the maximum achievable delivery value using a subset of the first $i$ parcels ($i \in \{0, 1, \dots, n\}$) subject to a vehicle weight capacity of $w$ ($w \in \{0, 1, \dots, W\}$).

#### Q12. State the Bellman recurrence relation for 0/1 Knapsack.
**Answer:**  
For each item $i$ and weight limit $w$:
$$dp[i][w] = \begin{cases}
dp[i-1][w] & \text{if } w_i > w \quad (\text{item too heavy}) \\
\max(dp[i-1][w], v_i + dp[i-1][w - w_i]) & \text{if } w_i \le w \quad (\text{exclude or include})
\end{cases}$$
Base cases: $dp[0][w] = 0$ for all $w$, and $dp[i][0] = 0$ for all $i$.

#### Q13. How does backtracking work to identify the selected parcels?
**Answer:**  
We start at the bottom-right corner of the DP table: cell $(n, W)$.
1. For $i$ from $n$ down to 1:
2. Compare $dp[i][w]$ with $dp[i-1][w]$.
3. If $dp[i][w] \ne dp[i-1][w]$, parcel $i-1$ **must have been included** in the optimal solution. We append it to the selected list, subtract its weight $w_{i-1}$ from $w$, and continue.
4. If $dp[i][w] == dp[i-1][w]$, parcel $i-1$ **was excluded**. We leave $w$ unchanged and decrement $i$.
5. We stop when $i = 0$ or $w = 0$.

#### Q14. What are the time and space complexities of your 0/1 Knapsack implementation?
**Answer:**  
- **Time Complexity:** $O(n \times W)$, because we fill a 2D table of $(n + 1)$ rows and $(W + 1)$ columns, performing $O(1)$ operations per cell.
- **Space Complexity:** $O(n \times W)$ to store the 2D DP matrix for backtracking item recovery.

#### Q15. Why is 0/1 Knapsack called a "pseudo-polynomial" time algorithm?
**Answer:**  
Because its time complexity $O(n \times W)$ is polynomial with respect to the **numeric value** of $W$, but exponential with respect to the **input size** of $W$ (which is $k = \log_2 W$ bits). If $W$ is encoded as a huge binary number, the runtime is $O(n \cdot 2^k)$, which is exponential in terms of input length.

#### Q16. Can the space complexity of 0/1 Knapsack be reduced to $O(W)$?
**Answer:**  
Yes. If we only need the maximum achievable value, we can use a 1D array of size $(W + 1)$ updated backwards from $W$ down to $w_i$. However, to recover the exact list of chosen parcel objects, preserving the full 2D matrix or state bitmasks is required.

---

### SECTION 4: MODULE 3 — DIJKSTRA'S ALGORITHM

#### Q17. What problem does Dijkstra's Algorithm solve in your system?
**Answer:**  
It solves the **Single-Source Shortest Path (SSSP)** problem on a weighted road network. It finds the shortest driving distance and reconstructs the road sequence from the courier depot to every delivery location.

#### Q18. What data structure did you use for Dijkstra's priority queue, and why?
**Answer:**  
Python's built-in `heapq` module, which implements a binary **Min-Heap**. A binary min-heap allows:
- Extracting the minimum distance vertex in $O(\log V)$ time.
- Inserting an updated neighbor distance in $O(\log V)$ time.
Without a heap (using a linear array scan), finding the minimum would take $O(V)$, leading to an inferior total runtime of $O(V^2)$.

#### Q19. What is edge relaxation in Dijkstra's algorithm?
**Answer:**  
Relaxation is the process of testing whether the shortest path to vertex $v$ found so far can be improved by passing through vertex $u$:
$$\text{If } \text{dist}[u] + \text{weight}(u, v) < \text{dist}[v] \implies \text{dist}[v] = \text{dist}[u] + \text{weight}(u, v), \quad \text{predecessor}[v] = u$$

#### Q20. Why does Dijkstra's Algorithm fail if the graph has negative edge weights?
**Answer:**  
Dijkstra is a greedy algorithm. Once a vertex $u$ is popped from the priority queue, Dijkstra assumes its shortest path is permanently finalized. If a negative edge exists elsewhere in the graph, visiting that edge later could decrease the cost of reaching $u$, violating the greedy choice property. (In road networks, distances are physical and strictly positive, so this constraint is naturally satisfied).

#### Q21. What is the total time and space complexity of your Dijkstra implementation?
**Answer:**  
- **Time Complexity:** $O((V + E) \log V)$ with a binary min-heap, where $V$ is number of locations and $E$ is number of road edges.
- **Space Complexity:** $O(V + E)$ for the adjacency list representation, distance array, predecessor dictionary, and priority queue.

#### Q22. How do you reconstruct the shortest path between a source and a target?
**Answer:**  
Using the `predecessors` dictionary created during relaxation. We start at the `target` node and traverse backwards: `curr = predecessors[curr]` until we reach the `source`. We then reverse the list to obtain the forward route `[source, ..., target]`.

#### Q23. How does your implementation handle an unreachable location?
**Answer:**  
Its tentative distance remains initialized to `float('inf')` (Infinity) and its predecessor remains `None`. In the UI, unreachable locations are highlighted in red and excluded from route loops to prevent infinite loops.

---

### SECTION 5: MODULE 4 — NEAREST NEIGHBOR TSP APPROXIMATION

#### Q24. What is the Traveling Salesperson Problem (TSP)?
**Answer:**  
TSP seeks the minimum-weight Hamiltonian cycle: a closed circuit that starts at a designated depot, visits every required customer location exactly once, and returns to the depot.

#### Q25. What is the computational complexity class of TSP?
**Answer:**  
TSP is **NP-Hard** in both the general case and the Metric case. Finding the exact optimal tour requires exponential time ($O(2^V V^2)$ via Bellman-Held-Karp Dynamic Programming) or factorial time ($O(V!)$ via Brute Force), which is computationally infeasible for large delivery networks.

#### Q26. How does the Nearest Neighbor heuristic work?
**Answer:**  
It is a greedy approximation heuristic:
1. Start at the central Courier Depot and mark it visited.
2. From the current location, evaluate all unvisited destination locations and travel to the one with the minimum distance.
3. Mark the selected location as visited, set it as the current node, and repeat until all locations have been visited.
4. Finally, travel from the last visited customer location back to the Depot.

#### Q27. What happens in your system if there is no direct road between two locations?
**Answer:**  
Our system precomputes an all-pairs shortest path matrix using Dijkstra's Algorithm. When Nearest Neighbor decides to visit location $B$ from location $A$, and no direct edge exists, it automatically retrieves the shortest path and distance through intermediate road junctions from Dijkstra's results.

#### Q28. What are the key limitations of the Nearest Neighbor heuristic?
**Answer:**  
- It makes **myopic, locally greedy decisions** without considering future legs.
- It can paint the courier into a corner, leaving the last remaining stop far away from the depot and resulting in an extraordinarily long, expensive return journey.
- On Metric TSP graphs, its approximation ratio is bounded by $\frac{1}{2}\lceil \log_2 V \rceil + \frac{1}{2} = O(\log V)$, and on arbitrary graphs it can perform arbitrarily poorly.

#### Q29. What is the time complexity of the Nearest Neighbor algorithm?
**Answer:**  
Given a precomputed distance matrix, from each of the $V$ locations we search through at most $V$ candidate unvisited neighbors. Thus, it takes:
$$V + (V - 1) + (V - 2) + \dots + 1 = \frac{V(V - 1)}{2} = \Theta(V^2)$$
So the tour generation time complexity is $O(V^2)$.

---

### SECTION 6: EMPIRICAL PERFORMANCE & BENCHMARKING

#### Q30. Why is `time.perf_counter()` preferred over `time.time()` for benchmarking?
**Answer:**  
`time.time()` returns wall-clock system time, which has lower resolution and can drift or jump backward if the operating system synchronizes with NTP servers. `time.perf_counter()` is a strictly monotonic, high-resolution hardware clock designed specifically for benchmarking execution times.

#### Q31. Why do you average execution times over multiple iterations?
**Answer:**  
A single run can be skewed by OS process scheduling, CPU thermal throttling, CPU cache misses, or Python garbage collection. Averaging over multiple runs (e.g. 5 iterations) smooths out anomalies to reveal the true asymptotic scaling behavior.

#### Q32. What were the empirical runtimes measured across your four test scales?
**Answer:**  
- **Scale 1 (10P / 5L):** Merge Sort: 0.035 ms, Knapsack: 0.169 ms, Dijkstra: 0.009 ms, TSP: 0.054 ms.
- **Scale 2 (100P / 20L):** Merge Sort: 0.313 ms, Knapsack: 1.973 ms, Dijkstra: 0.029 ms, TSP: 0.821 ms.
- **Scale 3 (500P / 50L):** Merge Sort: 2.223 ms, Knapsack: 13.272 ms, Dijkstra: 0.072 ms, TSP: 5.329 ms.
- **Scale 4 (1000P / 100L):** Merge Sort: 4.405 ms, Knapsack: 30.571 ms, Dijkstra: 0.132 ms, TSP: 25.246 ms.

#### Q33. Why did Knapsack take 30.57 ms at Scale 4 while Dijkstra took only 0.13 ms?
**Answer:**  
At Scale 4, Knapsack evaluated $n = 1000$ parcels with capacity $W = 100$, generating a table of $1000 \times 100 = 100,000$ state transitions. In contrast, Dijkstra at Scale 4 evaluated a graph with only $V = 100$ vertices and $E = 178$ edges, performing only around $100 \log_2(100) \approx 664$ heap operations.

---

### SECTION 7: COMPARISONS, TRADEOFFS & ADVANCED QUESTIONS

#### Q34. Compare Greedy algorithms with Dynamic Programming.
**Answer:**  
- **Greedy:** Makes a locally optimal choice at each step without looking ahead or reconsidering previous choices. It is fast (usually $O(n)$ or $O(n \log n)$), but only works when the problem exhibits the Greedy Choice Property.
- **Dynamic Programming:** Explores all possible decision branches by solving and caching overlapping subproblems. It guarantees global optimality for problems like 0/1 Knapsack, but requires more time and memory ($O(n \cdot W)$).

#### Q35. What is the difference between Dijkstra's Algorithm and Prim's Algorithm?
**Answer:**  
- **Prim's Algorithm:** Finds a **Minimum Spanning Tree (MST)** that connects all vertices with the minimum total edge weight. The key stored in the priority queue is simply the weight of the cheapest edge connecting $v$ to the tree.
- **Dijkstra's Algorithm:** Finds the **Shortest Path Tree (SPT)** from a specific source. The key stored in the priority queue is the **cumulative distance** from the source: $\text{dist}[u] + \text{weight}(u, v)$.

#### Q36. Could we use Bellman-Ford instead of Dijkstra?
**Answer:**  
Yes, Bellman-Ford also finds single-source shortest paths and can handle negative weights. However, Bellman-Ford runs in $O(V \cdot E)$ time. For non-negative road distances, Dijkstra's $O((V + E) \log V)$ is significantly faster.

#### Q37. What is Christofides' Algorithm for TSP?
**Answer:**  
Christofides' Algorithm is a polynomial-time approximation algorithm for Metric TSP that guarantees a tour with length at most **1.5 times the optimal tour** ($1.5$-approximation). It constructs an MST, finds a minimum-weight perfect matching on odd-degree vertices, creates an Eulerian circuit, and shortcuts repeated vertices.

#### Q38. How does the 2-Opt local search heuristic improve Nearest Neighbor routes?
**Answer:**  
Nearest Neighbor routes frequently contain crossed-over path segments. The 2-Opt heuristic systematically removes two non-adjacent edges and reconnects the endpoints in reverse order whenever doing so reduces the total tour distance, iteratively untangling edge crossings until a local minimum is reached.

#### Q39. Explain the end-to-end data pipeline when a user clicks "Execute Full Algorithmic Plan".
**Answer:**  
1. **Parcel Sorting:** Parcels are sorted by priority and deadline using manual Merge Sort ($O(n \log n)$).
2. **Knapsack Optimization:** The vehicle is packed with the highest-value parcel combination respecting vehicle capacity using 0/1 Knapsack DP ($O(n \cdot W)$).
3. **Stop Extraction:** Destination locations of only the packed parcels are extracted.
4. **All-Pairs Shortest Paths:** Dijkstra's Algorithm computes all-pairs shortest distances between locations ($O(V(V+E)\log V)$).
5. **TSP Tour Generation:** Nearest Neighbor sequences customer stops into an efficient depot-to-depot tour ($O(V^2)$).
6. **Visualization:** The web dashboard updates the capacity bar, KPIs, turn-by-turn segments, and SVG map canvas.

#### Q40. If a courier company grows from 1 vehicle to 50 vehicles, how would your algorithmic architecture adapt?
**Answer:**  
1. **Vehicle Packing:** Replace 0/1 Knapsack with the **Multiple Knapsack Problem (MKP)** or **Bin Packing Problem** to partition parcels across 50 vehicles.
2. **Routing:** Replace single TSP with the **Capacitated Vehicle Routing Problem (CVRP)**, clustering delivery hubs into 50 geographic zones (using K-Means or Clarke-Wright Savings) and running TSP independently within each zone.
