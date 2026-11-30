# MATHEMATICAL & ALGORITHMIC COMPLEXITY ANALYSIS

**Project:** Mini-Courier Planner  
**Institution:** K.R. Mangalam University  
**Subject:** Design & Analysis of Algorithms (DAA)  

This document provides formal mathematical analysis, proofs of correctness, asymptotic complexity derivations, and complete pseudocode for the four core algorithms implemented in **Mini-Courier Planner**.

---

## 1. MODULE 1: MERGE SORT (PARCEL PRIORITIZATION)

### 1.1 Problem Formulation
Given a sequence of $n$ parcels $A = \langle p_1, p_2, \dots, p_n \rangle$, rearrange $A$ into a permutation $A' = \langle p'_1, p'_2, \dots, p'_n \rangle$ such that for all $1 \le i < j \le n$, $p'_i \preceq p'_j$ under the courier priority relation $\preceq$:
$$p_a \preceq p_b \iff (\text{priority}(p_a) > \text{priority}(p_b)) \lor (\text{priority}(p_a) = \text{priority}(p_b) \land \text{deadline}(p_a) \le \text{deadline}(p_b))$$

### 1.2 Algorithmic Paradigm
**Divide and Conquer:**
1. **Divide:** Compute midpoint $q = \lfloor (p + r) / 2 \rfloor$ in $\Theta(1)$ time.
2. **Conquer:** Recursively sort sub-arrays $A[p \dots q]$ and $A[q+1 \dots r]$.
3. **Combine:** Merge the two sorted sub-arrays in $\Theta(n)$ linear time.

### 1.3 Formal Pseudocode
```python
FUNCTION merge_sort(A, p, r):
    IF p < r:
        q = (p + r) // 2
        merge_sort(A, p, q)
        merge_sort(A, q + 1, r)
        merge(A, p, q, r)

FUNCTION merge(A, p, q, r):
    n1 = q - p + 1
    n2 = r - q
    create arrays L[0 .. n1-1] and R[0 .. n2-1]
    FOR i = 0 TO n1 - 1: L[i] = A[p + i]
    FOR j = 0 TO n2 - 1: R[j] = A[q + 1 + j]
    
    i = 0, j = 0, k = p
    WHILE i < n1 AND j < n2:
        IF compare_parcels(L[i], R[j]) <= 0:
            A[k] = L[i]
            i = i + 1
        ELSE:
            A[k] = R[j]
            j = j + 1
        k = k + 1
        
    WHILE i < n1:
        A[k] = L[i]; i = i + 1; k = k + 1
    WHILE j < n2:
        A[k] = R[j]; j = j + 1; k = k + 1
```

### 1.4 Time Complexity Derivation (Master Theorem)
The recurrence relation for Merge Sort is:
$$T(n) = 2T(n/2) + \Theta(n)$$
Using the Master Theorem $T(n) = aT(n/b) + f(n)$:
- $a = 2, b = 2, f(n) = \Theta(n)$
- Critical exponent: $n^{\log_b a} = n^{\log_2 2} = n^1 = n$
- Since $f(n) = \Theta(n^{\log_b a}) = \Theta(n)$, this falls under **Case 2** of the Master Theorem.
$$\implies T(n) = \Theta(n^{\log_b a} \log n) = \Theta(n \log n)$$

- **Best Case:** $\Omega(n \log n)$ — Array is divided and merged regardless of initial order.
- **Average Case:** $\Theta(n \log n)$.
- **Worst Case:** $O(n \log n)$ — No degenerate cases exist.

### 1.5 Space Complexity
- **Auxiliary Space:** $O(n)$ required for the temporary sub-arrays $L$ and $R$.
- **Call Stack Space:** $O(\log n)$ recursion depth.
- **Total Space:** $O(n)$.
- **Stability:** **Yes**, because when $L[i]$ and $R[j]$ have equal keys, the condition `compare_parcels(L[i], R[j]) <= 0` selects $L[i]$ first, preserving the initial relative ordering.

---

## 2. MODULE 2: 0/1 KNAPSACK (OPTIMAL PACKAGE SELECTION)

### 2.1 Problem Formulation
Given $n$ parcels with positive integer weights $W_{item} = \langle w_1, w_2, \dots, w_n \rangle$ and values $V_{item} = \langle v_1, v_2, \dots, v_n \rangle$, and vehicle capacity $W \in \mathbb{Z}^+$, find a binary decision vector $x \in \{0, 1\}^n$ to:
$$\text{Maximize } \sum_{i=1}^n v_i x_i \quad \text{subject to} \quad \sum_{i=1}^n w_i x_i \le W$$

### 2.2 Proof of Overlapping Subproblems & Optimal Substructure
- **Optimal Substructure:** Consider an optimal solution $S$ for capacity $W$. If parcel $n \in S$, then $S' = S \setminus \{n\}$ must be an optimal solution for the subproblem with remaining items $\{1, \dots, n-1\}$ and reduced capacity $W - w_n$. If $S'$ were not optimal, a superior subset could replace it, contradicting the optimality of $S$.
- **Overlapping Subproblems:** Computing subproblem states recursively creates repeated calls to identical $(i, w)$ pairs. Dynamic Programming tabulates states in a 2D matrix of size $(n+1) \times (W+1)$.

### 2.3 Tabulation Recurrence Relation
$$dp[i][w] = \begin{cases}
0 & \text{if } i = 0 \text{ or } w = 0 \\
dp[i-1][w] & \text{if } w_i > w \\
\max(dp[i-1][w], v_i + dp[i-1][w - w_i]) & \text{if } w_i \le w
\end{cases}$$

### 2.4 Formal Pseudocode
```python
FUNCTION knapsack_01_dp(weights, values, n, W):
    dp = 2D array of dimension (n + 1) x (W + 1) initialized to 0
    
    FOR i = 1 TO n:
        FOR w = 0 TO W:
            IF weights[i - 1] <= w:
                dp[i][w] = MAX(dp[i - 1][w], values[i - 1] + dp[i - 1][w - weights[i - 1]])
            ELSE:
                dp[i][w] = dp[i - 1][w]
                
    // Backtracking Solution
    selected_items = []
    curr_w = W
    FOR i = n DOWNTO 1:
        IF dp[i][curr_w] != dp[i - 1][curr_w]:
            selected_items.append(i - 1)
            curr_w = curr_w - weights[i - 1]
            
    RETURN dp[n][W], selected_items
```

### 2.5 Complexity Analysis
- **Time Complexity:** The nested loops run for $i \in [1, n]$ and $w \in [0, W]$. Each table cell evaluation requires $\Theta(1)$ arithmetic operations. Total Time: $\Theta(n \cdot W)$.
- **Space Complexity:** $\Theta(n \cdot W)$ storage for the DP table and $O(n)$ for backtracking path recovery.
- **Pseudo-Polynomial Classification:** The algorithm runs in time polynomial in the numeric value $W$, but exponential in the binary input length of $W$ ($\log_2 W$ bits). When $W$ is polynomially bounded, DP is extremely fast.

---

## 3. MODULE 3: DIJKSTRA'S ALGORITHM (SHORTEST PATH ROUTING)

### 3.1 Problem Formulation
Given a weighted connected graph $G = (V, E)$ with non-negative edge weights $\omega(u, v) \ge 0$, and a source depot $s \in V$, find the minimum distance $\delta(s, v)$ and the corresponding shortest path for every vertex $v \in V$.

### 3.2 Formal Pseudocode (Min-Heap Priority Queue)
```python
FUNCTION dijkstra(graph, source):
    FOR EACH vertex v IN graph:
        dist[v] = INFINITY
        pred[v] = NULL
    dist[source] = 0.0
    
    pq = MinHeap()
    pq.push((0.0, source))
    visited = SET()
    
    WHILE pq IS NOT EMPTY:
        d, u = pq.pop_min()
        IF u IN visited: CONTINUE
        visited.add(u)
        
        FOR EACH (v, weight) IN graph[u]:
            IF dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                pred[v] = u
                pq.push((dist[v], v))
                
    RETURN dist, pred
```

### 3.3 Complexity Analysis
- **Heap Insertions & Deletions:**
  - Vertices added to heap: $O(V)$ initial + at most $O(E)$ relaxations.
  - Each `heappop` costs $O(\log V)$, executing at most $|V|$ times $\implies O(V \log V)$.
  - Each edge relaxation performs a `heappush` costing $O(\log V)$, executing at most $|E|$ times $\implies O(E \log V)$.
- **Total Time Complexity:** $O((V + E) \log V)$.
- **Space Complexity:** $O(V + E)$ for adjacency list, distances, predecessors, and heap arrays.

---

## 4. MODULE 4: NEAREST NEIGHBOR TSP APPROXIMATION

### 4.1 Problem Formulation
Given a set of delivery stops $D \subseteq V$ and starting depot $s \in V$, find a closed tour visiting every node in $D$ and returning to $s$ that minimizes:
$$\text{Cost}(T) = \sum_{i=1}^{k} \text{dist}(t_i, t_{i+1}) \quad \text{where } t_1 = t_{k+1} = s$$

### 4.2 Formal Pseudocode
```python
FUNCTION nearest_neighbor_tsp(graph, depot, delivery_locations):
    dist_matrix, path_matrix = all_pairs_dijkstra(graph)
    unvisited = SET(delivery_locations)
    current = depot
    tour = [depot]
    total_dist = 0.0
    
    WHILE unvisited IS NOT EMPTY:
        nearest = NULL
        min_d = INFINITY
        FOR candidate IN unvisited:
            IF dist_matrix[current][candidate] < min_d:
                min_d = dist_matrix[current][candidate]
                nearest = candidate
                
        total_dist = total_dist + min_d
        tour.append(nearest)
        unvisited.remove(nearest)
        current = nearest
        
    // Return to Depot
    total_dist = total_dist + dist_matrix[current][depot]
    tour.append(depot)
    
    RETURN tour, total_dist
```

### 4.3 Complexity & Approximation Analysis
- **Time Complexity:** The greedy loop executes $|D|$ times. At step $k$, it scans $|D| - k$ unvisited nodes $\implies \sum_{k=1}^{|D|} (|D| - k) = \Theta(|D|^2) = O(V^2)$. Combined with all-pairs Dijkstra ($O(V \cdot (V + E) \log V)$), overall preprocessing and routing complete in polynomial time.
- **Approximation Ratio:**
  - For Metric TSP satisfying triangle inequality, Nearest Neighbor achieves an approximation ratio:
    $$\frac{\text{Cost}(T_{\text{NN}})}{\text{Cost}(T_{\text{OPT}})} \le \frac{1}{2} \lceil \log_2 |V| \rceil + \frac{1}{2} = O(\log V)$$
  - It does not guarantee optimal solutions because decisions are purely local and myopic, but operates in $O(V^2)$ rather than Held-Karp's exact $O(V^2 2^V)$.

---

## 5. COMPARATIVE COMPLEXITY MATRIX

| Feature | Merge Sort | 0/1 Knapsack DP | Dijkstra's Algorithm | Nearest Neighbor TSP |
| :--- | :--- | :--- | :--- | :--- |
| **Paradigm** | Divide & Conquer | Dynamic Programming | Greedy Strategy | Greedy Approximation |
| **Optimality** | Guaranteed Optimal | Guaranteed Optimal | Guaranteed Optimal | Heuristic Approximation |
| **Best-Case Time** | $\Omega(n \log n)$ | $\Theta(n \cdot W)$ | $O((V + E) \log V)$ | $\Theta(V^2)$ |
| **Worst-Case Time** | $O(n \log n)$ | $O(n \cdot W)$ | $O((V + E) \log V)$ | $\Theta(V^2)$ |
| **Space Complexity** | $O(n)$ | $O(n \cdot W)$ | $O(V + E)$ | $O(V)$ |
| **Stability / Integrity** | Stable | Exact subset recovery | Single-source exact | Deterministic tour |
