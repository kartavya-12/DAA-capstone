# COMPREHENSIVE TEST CASES AND VERIFICATION MATRIX

**Project:** Mini-Courier Planner  
**Institution:** K.R. Mangalam University  
**Subject:** Design & Analysis of Algorithms (DAA) Capstone  

This document provides formal test specifications, input vectors, expected outputs, verified actual outputs, and pass/fail statuses across all modules and critical algorithmic edge cases.

---

## 1. MODULE 1: MERGE SORT (PARCEL PRIORITIZATION)

| Test ID | Test Scenario | Input Data | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-MS-01** | Empty Input Array | `[]` | `[]`, zero trace | `[]`, trace length 0 | **PASS** |
| **TC-MS-02** | Single Parcel | `[{"parcel_id": "P01", "priority": 3, "deadline": 14}]` | Single item unchanged | `[{"parcel_id": "P01", ...}]` | **PASS** |
| **TC-MS-03** | Priority Ordering | `[P1(prio=1), P2(prio=5), P3(prio=3)]` | `[P2, P3, P1]` (descending) | `['P2', 'P3', 'P1']` | **PASS** |
| **TC-MS-04** | Equal Priority Tie-Breaker | `[P_Late(prio=4, d=18), P_Early(prio=4, d=10), P_Mid(prio=4, d=14)]` | `[P_Early, P_Mid, P_Late]` | `['P_Early', 'P_Mid', 'P_Late']` | **PASS** |
| **TC-MS-05** | Identical Priority & Deadline | `[P_A(prio=3, d=12), P_B(prio=3, d=12)]` | `[P_A, P_B]` (stable preserving) | `['P_A', 'P_B']` | **PASS** |
| **TC-MS-06** | Reverse-Ordered Array | 9 parcels with priorities 1 through 9 | Prioritized descending from 9 down to 1 | Index 0 priority 9, Index 8 priority 1 | **PASS** |
| **TC-MS-07** | Merge Trace Generation | 4 parcels unsorted | Trace list with both 'split' and 'merge' steps | `{'split', 'merge'}` both present in trace | **PASS** |

---

## 2. MODULE 2: 0/1 KNAPSACK DYNAMIC PROGRAMMING

| Test ID | Test Scenario | Input Data | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-KS-01** | Empty Parcels List | `parcels=[], W=20` | `max_val=0, selected=[], rem_cap=20` | `max_value: 0, selected: [], rem: 20` | **PASS** |
| **TC-KS-02** | Zero Vehicle Capacity | `parcels=[P1(wt=5, val=100)], W=0` | `max_val=0, rejected=[P1], rem_cap=0` | `max_value: 0, rejected: 1, rem: 0` | **PASS** |
| **TC-KS-03** | Textbook Classic Knapsack | `(2,3), (3,4), (4,5), (5,6); W=5` | `max_val=7.0, selected={P1, P2}, wt=5` | `max_value: 7.0, selected: ['P1', 'P2']` | **PASS** |
| **TC-KS-04** | Capacity Smaller than All Parcels | `parcels=[P1(wt=5), P2(wt=10)], W=2` | `max_val=0, selected=[], rejected=2` | `max_value: 0, selected: [], rem: 2` | **PASS** |
| **TC-KS-05** | Capacity Exceeds All Parcels | `parcels=[P1(2,50), P2(3,80), P3(5,120)], W=50` | `max_val=250.0, all 3 selected, rem=40` | `max_value: 250.0, selected: 3, rem: 40` | **PASS** |
| **TC-KS-06** | Backtracking Trace Validation | `parcels=[P1(3,30), P2(4,50)], W=7` | `max_val=80, non-empty backtrack log` | `max_value: 80, backtracking steps: 2` | **PASS** |

---

## 3. MODULE 3: DIJKSTRA'S SHORTEST PATH ALGORITHM

| Test ID | Test Scenario | Input Data | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-DJ-01** | Diamond Topology with Direct Edge | $A \to B(2) \to D(3)$ [5], $A \to C(6) \to D(1)$ [7], $A \to D(10)$ | $\text{dist}(A, D) = 5.0$ | `raw_distances['D'] = 5.0` | **PASS** |
| **TC-DJ-02** | Shortest Path Node Reconstruction | Source $A$, Target $D$ on Diamond Graph | `['A', 'B', 'D']` | `['A', 'B', 'D']` | **PASS** |
| **TC-DJ-03** | Source Equals Target | Source $A$, Target $A$ | $\text{dist}=0.0$, path `['A']` | $\text{dist}=0.0$, path `['A']` | **PASS** |
| **TC-DJ-04** | Disconnected Isolated Vertex | $A-B$ connected; vertex `Isolated` with 0 edges | $\text{dist}(A, \text{Isolated}) = \infty$, path `None` | `raw_distances['Isolated'] = inf, path=None` | **PASS** |
| **TC-DJ-05** | All-Pairs Dijkstra Matrix | Symmetric graph with 4 nodes | Symmetric matrix: $\text{dist}[u][v] = \text{dist}[v][u]$ | $\text{dist}(A, D) = \text{dist}(D, A) = 5.0$ | **PASS** |

---

## 4. MODULE 4: NEAREST NEIGHBOR TSP APPROXIMATION

| Test ID | Test Scenario | Input Data | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-TSP-01** | Tour Starts & Ends at Depot | 4-node ring with central Depot | `seq[0] == 'Depot'`, `seq[-1] == 'Depot'` | First stop `Depot`, last stop `Depot` | **PASS** |
| **TC-TSP-02** | Visits Every Required Location | Ring network: Depot, N1, N2, N3 | Unique nodes in tour equals graph nodes | Set of tour stops equals `{'Depot', 'N1', 'N2', 'N3'}` | **PASS** |
| **TC-TSP-03** | Subset Destinations (Dijkstra Detour) | Targets = `['N2']`, Depot has no direct road to N2 | Takes shortest path `Depot->N1->N2` and back | `total_distance = 10.0 km`, detour path used | **PASS** |
| **TC-TSP-04** | Empty Target Stops | `delivery_locations=[]` | `delivery_sequence=['Depot']`, `total_dist=0.0` | `delivery_sequence=['Depot']`, `dist=0.0` | **PASS** |
| **TC-TSP-05** | Segment Distance Summation | Full 4-node tour | $\sum \text{segment distances} == \text{total\_distance}$ | Segment sum: $24.70$ km == Total $24.70$ km | **PASS** |

---

## 5. AUTOMATED TEST SUITE SUMMARY

```
======================================================================
MINI-COURIER PLANNER: COMPREHENSIVE ALGORITHM TEST RUNNER
Academic Assignment - K.R. Mangalam University
======================================================================
Ran 23 tests in 0.002s
Result: ALL 23 TESTS PASSED (0 Failures, 0 Errors, 100% Success Rate)
======================================================================
```
All algorithmic components have been independently and rigorously verified.
