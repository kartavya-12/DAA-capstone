/**
 * Mini-Courier Planner - Frontend JavaScript Controller
 * Comprehensive client-side logic for university capstone logistics dashboard.
 */

// Application State
let appState = {
  parcels: [],
  sortedParcels: [],
  locations: [],
  roads: [],
  benchmarkData: null,
  activeRoute: null,
  activeDijkstra: null,
  activeKnapsack: null,
  sortTrace: []
};

// 40+ Curated University Viva Questions & Answers
const VIVA_QUESTIONS = [
  {
    q: "Q1. What is the overall objective of the Mini-Courier Planner project?",
    a: "The project integrates classical Design and Analysis of Algorithms (DAA) paradigms—Divide and Conquer (Merge Sort), Dynamic Programming (0/1 Knapsack), Greedy Graph Routing (Dijkstra's Algorithm), and Approximation Heuristics (Nearest Neighbor TSP)—into a realistic logistics automation system."
  },
  {
    q: "Q2. Why is Merge Sort preferred over QuickSort for parcel prioritization in this system?",
    a: "Merge Sort offers a guaranteed O(n log n) worst-case time complexity, avoiding QuickSort's O(n²) worst-case degradation. Crucially, Merge Sort is stable, meaning parcels with identical priorities preserve their arrival/deadline relative ordering."
  },
  {
    q: "Q3. What is the recurrence relation for Merge Sort and how is it solved?",
    a: "The recurrence is T(n) = 2T(n/2) + O(n). By Master Theorem Case 2 (where a = 2, b = 2, and f(n) = n = n^(log_b a)), the solution is Θ(n log n)."
  },
  {
    q: "Q4. What is the space complexity of Merge Sort, and why is it O(n)?",
    a: "Merge Sort requires O(n) auxiliary space to store temporary left and right sub-arrays during the merging phase. The recursion call stack uses O(log n) space."
  },
  {
    q: "Q5. How is parcel prioritization defined mathematically?",
    a: "A two-tiered comparator: Primary criterion is priority (descending, priority 5 > priority 1). Secondary criterion for equal priority is delivery deadline (ascending, earlier deadline first)."
  },
  {
    q: "Q6. Why can't we use a greedy approach (fractional knapsack) for parcel vehicle packing?",
    a: "Physical courier parcels are indivisible (discrete 0/1 entities). The greedy approach fails because choosing parcels solely by highest value-to-weight ratio can leave empty capacity that could have accommodated higher total value combinations."
  },
  {
    q: "Q7. What is the DP state definition for our 0/1 Knapsack implementation?",
    a: "dp[i][w] denotes the maximum delivery value achievable using a subset of the first i parcels with a maximum permissible vehicle capacity w."
  },
  {
    q: "Q8. State the Bellman recurrence relation for 0/1 Knapsack.",
    a: "dp[i][w] = dp[i-1][w] when weight[i-1] > w; otherwise max(dp[i-1][w], value[i-1] + dp[i-1][w - weight[i-1]])."
  },
  {
    q: "Q9. What are the time and space complexities of 0/1 Knapsack DP?",
    a: "Time Complexity: O(n × W). Space Complexity: O(n × W) for the 2D DP matrix, where n is number of parcels and W is the integer vehicle capacity."
  },
  {
    q: "Q10. Why is 0/1 Knapsack considered 'pseudo-polynomial' rather than strictly polynomial?",
    a: "Its time complexity depends on the numeric magnitude of W rather than the number of input bits. Since W requires log2(W) bits to represent, O(n × W) is exponential in terms of the input length of W."
  },
  {
    q: "Q11. How do we backtrack through the DP table to identify selected parcels?",
    a: "Start at cell (n, W). If dp[i][w] != dp[i-1][w], parcel i-1 was included: append it to selected list, decrement w by weight[i-1], and decrement i. If equal, parcel i-1 was rejected: simply decrement i."
  },
  {
    q: "Q12. What graph representation is used and why?",
    a: "An adjacency list representation: dict mapping each node to a list of (neighbor, weight) tuples. It uses O(V + E) space, which is optimal for sparse road networks compared to an O(V²) adjacency matrix."
  },
  {
    q: "Q13. How does Dijkstra's Algorithm find the single-source shortest path?",
    a: "It maintains tentative shortest distances initialized to infinity (0 for source) and iteratively extracts the unvisited vertex with minimum tentative distance from a Min-Heap priority queue, relaxing all its outgoing edges."
  },
  {
    q: "Q14. What is the edge relaxation condition in Dijkstra?",
    a: "If dist[u] + weight(u, v) < dist[v], then dist[v] = dist[u] + weight(u, v) and predecessor[v] = u."
  },
  {
    q: "Q15. Why does Dijkstra fail on graphs with negative edge weights?",
    a: "Dijkstra is greedy: once a node is popped from the priority queue, it is marked permanently finalized. A negative edge encountered later could lower the distance to an already-visited vertex, violating the greedy invariant."
  },
  {
    q: "Q16. What is the time complexity of Dijkstra using a Min-Heap (heapq)?",
    a: "O((V + E) log V). There are at most V delete-min operations (each O(log V)) and at most E key insertions/relaxations (each O(log V))."
  },
  {
    q: "Q17. How does the system handle disconnected nodes or unreachable destinations?",
    a: "Unreachable nodes retain an infinite distance (float('inf')). In the route planner, unreachable nodes are safely quarantined in the 'unvisited/unreachable' alert list, preventing crashes."
  },
  {
    q: "Q18. What is the Traveling Salesperson Problem (TSP) and what is its complexity class?",
    a: "TSP asks for the minimum-weight Hamiltonian cycle visiting every vertex exactly once and returning to the depot. It is proven NP-Hard in the general and metric cases."
  },
  {
    q: "Q19. What exact algorithms exist for TSP and why did we choose Nearest Neighbor?",
    a: "Exact solutions include Brute Force (O(V!)) and Held-Karp Dynamic Programming (O(V² 2^V)). For practical courier dispatching, exponential time is prohibitive, so we implement the Nearest Neighbor heuristic (O(V²))."
  },
  {
    q: "Q20. What is the Nearest Neighbor heuristic algorithm for TSP?",
    a: "Starting at the depot, the courier iteratively advances to the closest unvisited delivery stop until all stops are visited, then traverses back to the depot."
  },
  {
    q: "Q21. What happens in our TSP planner when no direct road exists between two customer locations?",
    a: "The planner invokes all-pairs shortest paths computed via Dijkstra's Algorithm to navigate intermediate road junctions, ensuring realistic graph traversals."
  },
  {
    q: "Q22. What are the key limitations of the Nearest Neighbor heuristic?",
    a: "It makes myopic, locally optimal choices without looking ahead. In the worst case, it can get trapped in a corner and be forced into an extremely expensive closing leg back to the depot."
  },
  {
    q: "Q23. What is the approximation ratio of Nearest Neighbor TSP on metric graphs?",
    a: "On metric graphs, Nearest Neighbor has an approximation ratio of O(log V). In non-metric graphs, the ratio can be unbounded."
  },
  {
    q: "Q24. How do you measure execution time accurately in Python?",
    a: "Using time.perf_counter(), which provides the highest resolution monotonic clock available on Windows and Unix platforms, unaffected by system time adjustments."
  },
  {
    q: "Q25. Why do we average benchmarks over multiple iterations?",
    a: "A single iteration can be skewed by OS background processes, CPU frequency scaling, or garbage collection. Averaging over multiple iterations yields stable, representative empirical data."
  },
  {
    q: "Q26. What was the measured runtime scaling for Merge Sort across our tested scales?",
    a: "Runtimes scaled cleanly: ~0.035 ms for 10 parcels, ~0.31 ms for 100 parcels, ~2.2 ms for 500 parcels, and ~4.4 ms for 1000 parcels, aligning with O(n log n)."
  },
  {
    q: "Q27. How does the Knapsack runtime behave when both n and W increase?",
    a: "The execution time grows proportionally to the product n × W, taking ~0.17 ms for (10, W=30) and ~30.5 ms for (1000, W=100)."
  },
  {
    q: "Q28. What is the space optimization technique for 0/1 Knapsack if only the max value is needed?",
    a: "A 1D array of size (W + 1) traversed backwards from W down to wt, reducing space from O(nW) to O(W). However, recovering the chosen items requires the full 2D table or bitmask checkpoints."
  },
  {
    q: "Q29. What is the difference between Prim's algorithm and Dijkstra's algorithm?",
    a: "Prim's builds a Minimum Spanning Tree (minimizing total tree edge weight) with key = edge weight. Dijkstra builds Shortest Path Trees from a root (minimizing cumulative path distance) with key = cumulative dist[u] + weight."
  },
  {
    q: "Q30. Could Bellman-Ford be used in this system?",
    a: "Yes, but Bellman-Ford runs in O(V × E) time. Since road distances are strictly positive, Dijkstra's O((V + E) log V) is significantly faster."
  },
  {
    q: "Q31. What is an Adjacency Matrix and why was it not chosen for graph storage?",
    a: "A V×V matrix where cell [u][v] stores edge weight. It consumes O(V²) space even if roads are sparse, and discovering neighbors requires O(V) scan time per vertex."
  },
  {
    q: "Q32. How does Divide and Conquer work in Merge Sort?",
    a: "1. Divide: Split array into two halves at mid = n // 2. 2. Conquer: Recursively sort both halves. 3. Combine: Linearly merge the two sorted halves into one sorted array."
  },
  {
    q: "Q33. What is Principle of Optimality in Dynamic Programming?",
    a: "An optimal policy has the property that whatever the initial state and initial decision are, the remaining decisions must constitute an optimal policy with regard to the state resulting from the first decision."
  },
  {
    q: "Q34. How does the courier system handle duplicate parcel priorities?",
    a: "When priorities match, the comparator uses the delivery deadline (earlier hour first). If deadlines match, it uses parcel_id as a stable deterministic tie-breaker."
  },
  {
    q: "Q35. What is the difference between an approximation algorithm and a heuristic?",
    a: "An approximation algorithm provides a mathematically proven bound on the worst-case solution quality relative to the optimal. A heuristic is an intuitive rule-of-thumb that performs well in practice without formal guarantees."
  },
  {
    q: "Q36. What is Christofides' Algorithm for TSP?",
    a: "A polynomial-time approximation algorithm for Metric TSP that guarantees a tour no longer than 1.5 times the optimal tour using Minimum Spanning Trees and Minimum Weight Perfect Matching."
  },
  {
    q: "Q37. How is time.perf_counter() different from time.time()?",
    a: "time.time() measures wall-clock epoch time and can jump backward if system clock syncs occur. time.perf_counter() is strictly monotonic and offers nanosecond-level resolution."
  },
  {
    q: "Q38. What is the amortized complexity of heap operations in Python's heapq?",
    a: "heappush and heappop are both worst-case O(log k) where k is the number of elements in the heap. heapify takes O(k) linear time."
  },
  {
    q: "Q39. Can the Nearest Neighbor route cross over itself?",
    a: "Yes. Because Nearest Neighbor doesn't optimize globally, 2-opt edge crossings often occur. A common post-processing optimization is 2-Opt local search."
  },
  {
    q: "Q40. Explain the full flow when the user clicks 'Execute Full Algorithmic Plan'.",
    a: "Parcels are sorted via Merge Sort; 0/1 Knapsack packs the highest-value subset within vehicle capacity; unique customer destinations are extracted; Dijkstra computes shortest paths; Nearest Neighbor builds the depot-to-depot tour; and the dashboard visualizes the results."
  }
];

// Initialize on DOM ready
document.addEventListener("DOMContentLoaded", async () => {
  setupNavigation();
  await loadSystemState();
  renderVivaAccordion();

  // Support URL hash routing (e.g. #page-parcels, #page-knapsack)
  if (window.location.hash) {
    const target = window.location.hash.substring(1);
    if (document.getElementById(target)) {
      navigateTo(target);
    }
  }

  // Auto-run complete plan on initial load so the dashboard is immediately populated with active route and packing
  await runCompletePlan();
});

// Setup sidebar tab navigation
function setupNavigation() {
  const navItems = document.querySelectorAll(".nav-item");
  navItems.forEach(item => {
    item.addEventListener("click", () => {
      const targetPageId = item.getAttribute("data-page");
      navigateTo(targetPageId);
    });
  });
}

function navigateTo(pageId) {
  document.querySelectorAll(".nav-item").forEach(i => i.classList.remove("active"));
  document.querySelectorAll(".page-view").forEach(p => p.classList.remove("active"));

  const targetNav = document.querySelector(`.nav-item[data-page="${pageId}"]`);
  if (targetNav) targetNav.classList.add("active");

  const targetPage = document.getElementById(pageId);
  if (targetPage) targetPage.classList.add("active");

  // Update Topbar Title
  const titles = {
    "page-overview": ["System Overview", "Integrated Algorithmic Logistics Pipeline"],
    "page-parcels": ["Parcel Management & Prioritization", "Manual Divide & Conquer Merge Sort | O(n log n)"],
    "page-knapsack": ["Packing Optimization", "0/1 Knapsack Dynamic Programming | O(n × W)"],
    "page-network": ["Delivery Network Graph", "Dijkstra's Single-Source Shortest Path using Min-Heap"],
    "page-route": ["Delivery Route Optimization", "Nearest Neighbor TSP Greedy Approximation Heuristic"],
    "page-benchmarks": ["Performance Analysis", "Empirical Execution Benchmarks & Matplotlib Charts"],
    "page-learning": ["Algorithm Learning Center", "Comprehensive University Viva & Pseudocode Preparation"]
  };

  if (titles[pageId]) {
    document.getElementById("pageHeading").innerText = titles[pageId][0];
    document.getElementById("pageSubheading").innerText = titles[pageId][1];
  }

  // Redraw canvases when relevant tabs become visible
  if (pageId === "page-network") renderNetworkCanvas("networkSvgCanvas");
  if (pageId === "page-route") renderNetworkCanvas("tspRouteSvgCanvas", true);
  if (pageId === "page-overview") renderNetworkCanvas("overviewSvgCanvas", true);
}

// Fetch Initial State from Backend
async function loadSystemState() {
  try {
    const res = await fetch("/api/state");
    const data = await res.json();
    if (data.status === "success") {
      appState.parcels = data.parcels || [];
      appState.locations = data.locations || [];
      appState.roads = data.roads || [];
      appState.benchmarkData = data.benchmarkData;

      updateOverviewKPIs();
      populateParcelsTable(appState.parcels);
      populateDropdowns();
      renderNetworkCanvas("overviewSvgCanvas");
      renderNetworkCanvas("networkSvgCanvas");

      if (appState.benchmarkData) {
        populateBenchmarkTable(appState.benchmarkData);
      }
    }
  } catch (err) {
    showToast("Error connecting to Python backend: " + err.message, "error");
  }
}

// Update Overview Stats
function updateOverviewKPIs() {
  document.getElementById("statTotalParcels").innerText = appState.parcels.length;
  document.getElementById("statTotalLocations").innerText = appState.locations.length;
  document.getElementById("statTotalRoads").innerText = `${appState.roads.length} Connected Roads`;

  if (appState.activeKnapsack) {
    document.getElementById("statPackedParcels").innerText = appState.activeKnapsack.selected_parcels.length;
    document.getElementById("statPackingValue").innerText = `Value: ₹${appState.activeKnapsack.max_value.toFixed(2)}`;
  } else {
    document.getElementById("statPackedParcels").innerText = "0";
    document.getElementById("statPackingValue").innerText = "Awaiting Packing";
  }

  if (appState.activeRoute) {
    document.getElementById("statTotalDistance").innerText = `${appState.activeRoute.total_distance.toFixed(1)} km`;
    document.getElementById("statRouteStops").innerText = `${appState.activeRoute.total_stops} Customer Stops`;
  }
}

// Populate Location Dropdowns
function populateDropdowns() {
  const locSelects = [
    document.getElementById("addDestination"),
    document.getElementById("dijkstraSource"),
    document.getElementById("dijkstraTarget"),
    document.getElementById("tspDepotSelect"),
    document.getElementById("roadFromSelect"),
    document.getElementById("roadToSelect")
  ];

  locSelects.forEach(select => {
    if (!select) return;
    const isTarget = select.id === "dijkstraTarget";
    select.innerHTML = isTarget ? '<option value="">-- All Reachable Locations --</option>' : '';

    appState.locations.forEach(loc => {
      const opt = document.createElement("option");
      opt.value = loc.id;
      opt.text = `${loc.name} (${loc.id})`;
      if (loc.type === "depot" && (select.id === "dijkstraSource" || select.id === "tspDepotSelect")) {
        opt.selected = true;
      }
      select.appendChild(opt);
    });
  });
}

// Populate Parcels Table
function populateParcelsTable(parcels) {
  const tbody = document.getElementById("parcelsTableBody");
  tbody.innerHTML = "";

  if (!parcels || parcels.length === 0) {
    tbody.innerHTML = '<tr><td colspan="8" class="text-center text-muted">No parcels found. Add one or load a dataset.</td></tr>';
    return;
  }

  parcels.forEach(p => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${p.parcel_id}</strong></td>
      <td>${p.customer_name}</td>
      <td><span class="badge badge-info">${p.destination}</span></td>
      <td>${p.weight} kg</td>
      <td>${p.deadline}:00 hrs</td>
      <td><span class="badge badge-p${p.priority}">Priority ${p.priority}</span></td>
      <td>₹${Number(p.value).toFixed(2)}</td>
      <td>
        <button class="btn btn-sm btn-danger" onclick="deleteParcel('${p.parcel_id}')">Delete</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
}

// Toggle Parcel Views (All, Sorted, Trace)
function toggleParcelView(view) {
  document.getElementById("tabAllParcels").classList.toggle("active", view === "all");
  document.getElementById("tabSortedParcels").classList.toggle("active", view === "sorted");
  document.getElementById("tabSortTrace").classList.toggle("active", view === "trace");

  const tableContainer = document.getElementById("parcelsTableContainer");
  const traceContainer = document.getElementById("sortTraceContainer");

  if (view === "trace") {
    tableContainer.classList.add("hidden");
    traceContainer.classList.remove("hidden");
    renderSortTrace();
  } else {
    tableContainer.classList.remove("hidden");
    traceContainer.classList.add("hidden");
    populateParcelsTable(view === "sorted" ? appState.sortedParcels : appState.parcels);
  }
}

// Render Merge Sort Recursive Trace Logs
function renderSortTrace() {
  const list = document.getElementById("sortTraceList");
  list.innerHTML = "";

  if (!appState.sortTrace || appState.sortTrace.length === 0) {
    list.innerHTML = '<p class="text-muted">No merge trace recorded yet. Click "Run Merge Sort" to generate.</p>';
    return;
  }

  appState.sortTrace.forEach((step, idx) => {
    const div = document.createElement("div");
    div.className = "card mb-2";
    div.style.padding = "10px 14px";
    div.style.borderLeft = step.action === "merge" ? "4px solid #10b981" : "4px solid #0ea5e9";

    if (step.action === "merge") {
      div.innerHTML = `
        <strong>Step ${idx + 1} [MERGE at Depth ${step.depth}]:</strong><br>
        Left Sub-array: <code>[${step.left_ids.join(", ")}]</code> + Right Sub-array: <code>[${step.right_ids.join(", ")}]</code><br>
        <span class="text-success">➜ Merged Ordered Result:</span> <code>[${step.merged_ids.join(", ")}]</code>
      `;
    } else {
      div.innerHTML = `
        <strong>Step ${idx + 1} [DIVIDE at Depth ${step.depth}]:</strong> Split at index ${step.mid_index}<br>
        Left: <code>[${step.left_ids.join(", ")}]</code> | Right: <code>[${step.right_ids.join(", ")}]</code>
      `;
    }
    list.appendChild(div);
  });
}

// Execute Merge Sort
async function runMergeSort() {
  try {
    const res = await fetch("/api/parcels/sort", { method: "POST" });
    const data = await res.json();
    if (data.status === "success") {
      appState.sortedParcels = data.sorted_parcels;
      appState.sortTrace = data.trace;
      toggleParcelView("sorted");
      showToast(`Merge Sort Completed: Prioritized ${data.sorted_parcels.length} parcels in O(n log n).`, "success");
    }
  } catch (err) {
    showToast("Merge Sort Error: " + err.message, "error");
  }
}

// Execute 0/1 Knapsack
async function runKnapsack() {
  const cap = parseInt(document.getElementById("vehicleCapacityInput").value) || 25;
  try {
    const res = await fetch("/api/knapsack/solve", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ capacity: cap, use_sorted: true })
    });
    const data = await res.json();
    if (data.status === "success") {
      appState.activeKnapsack = data;
      renderKnapsackResults(data);
      updateOverviewKPIs();
      showToast(`0/1 Knapsack Solved! Max delivery value: ₹${data.max_value.toFixed(2)}`, "success");
    }
  } catch (err) {
    showToast("Knapsack Error: " + err.message, "error");
  }
}

function renderKnapsackResults(data) {
  document.getElementById("knapMaxValue").innerText = `₹${data.max_value.toFixed(2)}`;
  document.getElementById("knapTotalWeight").innerText = `${data.total_weight} kg`;
  document.getElementById("knapRemainingCap").innerText = `Available: ${data.remaining_capacity} kg`;
  document.getElementById("knapSelectedCount").innerText = data.selected_parcels.length;
  document.getElementById("knapRejectedCount").innerText = data.rejected_parcels.length;

  // Selected table
  const selBody = document.getElementById("knapSelectedTableBody");
  selBody.innerHTML = "";
  data.selected_parcels.forEach(p => {
    selBody.innerHTML += `
      <tr>
        <td><strong>${p.parcel_id}</strong></td>
        <td>${p.customer_name}</td>
        <td><span class="badge badge-info">${p.destination}</span></td>
        <td>${p.weight} kg</td>
        <td class="text-success font-bold">₹${Number(p.value).toFixed(2)}</td>
      </tr>
    `;
  });

  // Rejected table
  const rejBody = document.getElementById("knapRejectedTableBody");
  rejBody.innerHTML = "";
  data.rejected_parcels.forEach(p => {
    rejBody.innerHTML += `
      <tr>
        <td><strong>${p.parcel_id}</strong></td>
        <td>${p.customer_name}</td>
        <td><span class="badge badge-warning">${p.destination}</span></td>
        <td>${p.weight} kg</td>
        <td class="text-muted">₹${Number(p.value).toFixed(2)}</td>
      </tr>
    `;
  });

  // Render DP Table Grid
  renderDPTable(data.dp_table, data.dp_dimensions);

  // Render Backtracking Steps
  const btList = document.getElementById("knapBacktrackingList");
  btList.innerHTML = "";
  data.backtracking_steps.forEach(step => {
    const p = document.createElement("p");
    p.style.fontSize = "12px";
    p.style.marginBottom = "6px";
    p.innerHTML = step.includes("SELECTED")
      ? `<span class="badge badge-success">INCLUDED</span> ${step}`
      : `<span class="badge badge-danger">EXCLUDED</span> ${step}`;
    btList.appendChild(p);
  });

  // Update Overview Capacity bar
  const cap = parseInt(document.getElementById("vehicleCapacityInput").value) || 25;
  const pct = Math.min(100, Math.round((data.total_weight / cap) * 100));
  document.getElementById("capacityBarFill").style.width = `${pct}%`;
  document.getElementById("capacityBadge").innerText = `${data.total_weight} / ${cap} kg (${pct}%)`;
  document.getElementById("capacityUsedText").innerText = `Utilized: ${data.total_weight} kg`;
  document.getElementById("capacityRemainingText").innerText = `Available: ${data.remaining_capacity} kg`;
}

function renderDPTable(table, dims) {
  const tblEl = document.getElementById("dpVisualTable");
  tblEl.innerHTML = "";
  if (!table || table.length === 0) return;

  if (dims) {
    document.getElementById("dpDimensionsBadge").innerText = `${dims.rows} rows × ${dims.cols} cols`;
  }

  // Header row (weights w)
  const thead = document.createElement("thead");
  const headerTr = document.createElement("tr");
  headerTr.innerHTML = '<th>Item (i) \\ Cap (w)</th>';
  const colsCount = table[0].length;
  for (let c = 0; c < colsCount; c++) {
    headerTr.innerHTML += `<th>w=${c}</th>`;
  }
  thead.appendChild(headerTr);
  tblEl.appendChild(thead);

  // Rows
  const tbody = document.createElement("tbody");
  table.forEach((row, i) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `<td><strong>i=${i}</strong></td>`;
    row.forEach(val => {
      const isHigh = val > 0;
      tr.innerHTML += `<td class="${isHigh ? 'dp-cell-highlight' : ''}">${val}</td>`;
    });
    tbody.appendChild(tr);
  });
  tblEl.appendChild(tbody);
}

// Execute Dijkstra Shortest Path
async function runDijkstra() {
  const src = document.getElementById("dijkstraSource").value || "Depot";
  const tgt = document.getElementById("dijkstraTarget").value;
  try {
    const res = await fetch("/api/network/dijkstra", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ source: src, target: tgt })
    });
    const data = await res.json();
    if (data.status === "success") {
      appState.activeDijkstra = data;
      renderDijkstraResults(data);
      renderNetworkCanvas("networkSvgCanvas");
      showToast(`Dijkstra Computed Shortest Paths from '${src}' in O((V+E)log V).`, "success");
    }
  } catch (err) {
    showToast("Dijkstra Error: " + err.message, "error");
  }
}

function renderDijkstraResults(data) {
  const tbody = document.getElementById("dijkstraDistancesTableBody");
  tbody.innerHTML = "";

  Object.entries(data.distances).forEach(([node, dist]) => {
    const path = data.target === node ? data.target_path : null;
    const pathStr = path ? path.join(" ➔ ") : (dist === 0 ? "Source Vertex" : "Available in all-pairs");
    tbody.innerHTML += `
      <tr>
        <td><strong>${node}</strong></td>
        <td>${dist !== "Infinity" ? `${dist} km` : '<span class="text-danger">Unreachable</span>'}</td>
        <td><code>${pathStr}</code></td>
      </tr>
    `;
  });

  const traceBox = document.getElementById("relaxationTraceContainer");
  traceBox.innerHTML = "";
  (data.relaxation_trace || []).slice(0, 30).forEach((t, i) => {
    const p = document.createElement("p");
    p.style.fontSize = "11px";
    p.style.marginBottom = "4px";
    if (t.relaxed) {
      p.innerHTML = `<strong>#${i+1} RELAXED:</strong> Edge (${t.from_node} ➔ ${t.to_node}, wt=${t.edge_weight}): Distance updated ${t.old_distance} ➔ <span class="text-success">${t.new_distance}</span>`;
    } else {
      p.innerHTML = `<span class="text-muted">#${i+1} SKIPPED: Edge (${t.from_node} ➔ ${t.to_node}): current dist ${t.current_distance} is shorter</span>`;
    }
    traceBox.appendChild(p);
  });
}

// Execute Nearest Neighbor TSP Route Planner
async function runTSP() {
  const depot = document.getElementById("tspDepotSelect").value || "Depot";
  try {
    const res = await fetch("/api/route/tsp", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ depot: depot })
    });
    const data = await res.json();
    if (data.status === "success") {
      appState.activeRoute = data;
      renderTSPResults(data);
      renderNetworkCanvas("tspRouteSvgCanvas", true);
      updateOverviewKPIs();
      showToast(`TSP Tour Computed: ${data.total_distance.toFixed(1)} km across ${data.total_stops} customer stops.`, "success");
    }
  } catch (err) {
    showToast("TSP Error: " + err.message, "error");
  }
}

function renderTSPResults(data) {
  document.getElementById("tspTotalDistance").innerText = `${data.total_distance.toFixed(1)} km`;
  document.getElementById("tspStopsCount").innerText = data.total_stops;
  document.getElementById("tspSegmentsCount").innerText = data.segments.length;

  const detours = data.segments.filter(s => !s.is_direct).length;
  document.getElementById("tspDirectVsDetour").innerText = `${detours} Dijkstra Detour Legs`;

  // Segments table
  const tbody = document.getElementById("tspSegmentsTableBody");
  tbody.innerHTML = "";
  data.segments.forEach((seg, i) => {
    const isReturn = seg.is_return_leg;
    tbody.innerHTML += `
      <tr>
        <td><strong>Leg ${i + 1}</strong></td>
        <td>${seg.from_node}</td>
        <td>${seg.to_node}</td>
        <td><strong>${seg.distance.toFixed(1)} km</strong></td>
        <td><code>${seg.intermediate_path.join(" ➔ ")}</code></td>
        <td>${isReturn ? '<span class="badge badge-warning">Return to Depot</span>' : (seg.is_direct ? '<span class="badge badge-success">Direct Road</span>' : '<span class="badge badge-info">Dijkstra Shortest Path</span>')}</td>
      </tr>
    `;
  });

  // Overview sequence pills
  const ovSeq = document.getElementById("overviewRouteSequence");
  ovSeq.innerHTML = "";
  data.delivery_sequence.forEach((stop, i) => {
    const isDepot = stop === data.depot;
    ovSeq.innerHTML += `<span class="stop-pill ${isDepot ? 'bg-blue-soft' : ''}">${stop}</span>`;
    if (i < data.delivery_sequence.length - 1) {
      ovSeq.innerHTML += `<span class="stop-arrow">➔</span>`;
    }
  });
}

// Execute Full Integrated Algorithmic Plan
async function runCompletePlan() {
  const cap = parseInt(document.getElementById("vehicleCapacityInput").value) || 25;
  const depot = document.getElementById("tspDepotSelect").value || "Depot";
  try {
    showToast("Executing Full Plan: Merge Sort ➔ 0/1 Knapsack ➔ Dijkstra ➔ Nearest Neighbor TSP...", "info");
    const res = await fetch("/api/plan/full", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ capacity: cap, depot: depot })
    });
    const data = await res.json();
    if (data.status === "success") {
      const plan = data.plan;
      appState.sortedParcels = plan.sorting_module.sorted_parcels;
      appState.sortTrace = plan.sorting_module.sort_trace;
      appState.activeKnapsack = plan.knapsack_module;
      appState.activeRoute = plan.routing_module;

      populateParcelsTable(appState.sortedParcels);
      renderKnapsackResults(plan.knapsack_module);
      renderTSPResults(plan.routing_module);
      renderNetworkCanvas("overviewSvgCanvas", true);
      renderNetworkCanvas("networkSvgCanvas");
      renderNetworkCanvas("tspRouteSvgCanvas", true);
      updateOverviewKPIs();

      showToast("Full Algorithmic Courier Plan Generated Successfully!", "success");
    }
  } catch (err) {
    showToast("Execution Error: " + err.message, "error");
  }
}

// Interactive SVG Canvas Graph Renderer
function renderNetworkCanvas(canvasId, highlightTSP = false) {
  const svg = document.getElementById(canvasId);
  if (!svg) return;
  svg.innerHTML = "";

  const locations = appState.locations;
  const roads = appState.roads;
  if (!locations || locations.length === 0) return;

  // Build node lookup
  const nodeMap = {};
  locations.forEach(loc => { nodeMap[loc.id] = loc; });

  // Create defs for marker arrows
  const defs = document.createElementNS("http://www.w3.org/2000/svg", "defs");
  defs.innerHTML = `
    <marker id="arrow-${canvasId}" viewBox="0 0 10 10" refX="22" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#d97706" />
    </marker>
  `;
  svg.appendChild(defs);

  // Group for edges
  const edgesGroup = document.createElementNS("http://www.w3.org/2000/svg", "g");
  edgesGroup.setAttribute("class", "graph-edges");

  roads.forEach(road => {
    const u = nodeMap[road.from];
    const v = nodeMap[road.to];
    if (!u || !v) return;

    const line = document.createElementNS("http://www.w3.org/2000/svg", "line");
    line.setAttribute("x1", u.x);
    line.setAttribute("y1", u.y);
    line.setAttribute("x2", v.x);
    line.setAttribute("y2", v.y);
    line.setAttribute("stroke", "#cbd5e1");
    line.setAttribute("stroke-width", "2");
    edgesGroup.appendChild(line);

    // Midpoint distance label
    const midX = (u.x + v.x) / 2;
    const midY = (u.y + v.y) / 2;
    const text = document.createElementNS("http://www.w3.org/2000/svg", "text");
    text.setAttribute("x", midX);
    text.setAttribute("y", midY - 3);
    text.setAttribute("fill", "#64748b");
    text.setAttribute("font-size", "10");
    text.setAttribute("font-weight", "600");
    text.setAttribute("text-anchor", "middle");
    text.textContent = `${road.distance}km`;
    edgesGroup.appendChild(text);
  });
  svg.appendChild(edgesGroup);

  // If TSP Route is active and highlighted, draw animated route overlay
  if (highlightTSP && appState.activeRoute && appState.activeRoute.full_route_path) {
    const routePath = appState.activeRoute.full_route_path;
    const routeGroup = document.createElementNS("http://www.w3.org/2000/svg", "g");

    for (let i = 0; i < routePath.length - 1; i++) {
      const u = nodeMap[routePath[i]];
      const v = nodeMap[routePath[i + 1]];
      if (u && v) {
        const routeLine = document.createElementNS("http://www.w3.org/2000/svg", "line");
        routeLine.setAttribute("x1", u.x);
        routeLine.setAttribute("y1", u.y);
        routeLine.setAttribute("x2", v.x);
        routeLine.setAttribute("y2", v.y);
        routeLine.setAttribute("stroke", "#d97706");
        routeLine.setAttribute("stroke-width", "3.5");
        routeLine.setAttribute("marker-end", `url(#arrow-${canvasId})`);
        routeLine.setAttribute("stroke-dasharray", "8, 4");
        routeGroup.appendChild(routeLine);
      }
    }
    svg.appendChild(routeGroup);
  }

  // Group for Nodes
  const nodesGroup = document.createElementNS("http://www.w3.org/2000/svg", "g");
  locations.forEach(loc => {
    const isDepot = loc.type === "depot";
    const g = document.createElementNS("http://www.w3.org/2000/svg", "g");
    g.style.cursor = "pointer";

    // Circle
    const circle = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    circle.setAttribute("cx", loc.x);
    circle.setAttribute("cy", loc.y);
    circle.setAttribute("r", isDepot ? "16" : "12");
    circle.setAttribute("fill", isDepot ? "#1e3a8a" : "#0ea5e9");
    circle.setAttribute("stroke", "#ffffff");
    circle.setAttribute("stroke-width", "2.5");
    g.appendChild(circle);

    // Node ID Label
    const text = document.createElementNS("http://www.w3.org/2000/svg", "text");
    text.setAttribute("x", loc.x);
    text.setAttribute("y", loc.y + (isDepot ? 28 : 24));
    text.setAttribute("fill", "#0f172a");
    text.setAttribute("font-size", "11");
    text.setAttribute("font-weight", "700");
    text.setAttribute("text-anchor", "middle");
    text.textContent = loc.name;
    g.appendChild(text);

    nodesGroup.appendChild(g);
  });
  svg.appendChild(nodesGroup);
}

// Populate Benchmark Table
function populateBenchmarkTable(data) {
  const tbody = document.getElementById("benchmarkTableBody");
  tbody.innerHTML = "";

  (data.summary_table || []).forEach((row, i) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>Scale ${i + 1}</strong></td>
      <td>${row.parcels}</td>
      <td>${row.locations}</td>
      <td><code>${row.merge_sort_ms.toFixed(4)} ms</code></td>
      <td><code>${row.knapsack_ms.toFixed(4)} ms</code></td>
      <td><code>${row.dijkstra_ms.toFixed(4)} ms</code></td>
      <td><code>${row.nearest_neighbor_ms.toFixed(4)} ms</code></td>
    `;
    tbody.appendChild(tr);
  });
}

// Trigger Live Benchmark Execution
async function triggerLiveBenchmark() {
  try {
    showToast("Running live empirical benchmarks across scales (iterations=3)...", "info");
    const res = await fetch("/api/benchmark/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ iterations: 3 })
    });
    const data = await res.json();
    if (data.status === "success") {
      appState.benchmarkData = data.benchmark_data;
      populateBenchmarkTable(data.benchmark_data);

      // Force refresh chart image timestamps to avoid browser caching
      const t = Date.now();
      document.getElementById("chartImgComparison").src = `/results/charts/algorithm_comparison.png?t=${t}`;
      document.getElementById("chartImgMergeSort").src = `/results/charts/merge_sort_runtime.png?t=${t}`;
      document.getElementById("chartImgKnapsack").src = `/results/charts/knapsack_runtime.png?t=${t}`;
      document.getElementById("chartImgDijkstra").src = `/results/charts/dijkstra_runtime.png?t=${t}`;
      document.getElementById("chartImgTSP").src = `/results/charts/nearest_neighbor_runtime.png?t=${t}`;

      showToast("Live Benchmarks Completed! Real execution times updated.", "success");
    }
  } catch (err) {
    showToast("Benchmark Error: " + err.message, "error");
  }
}

// Dataset Switcher
async function switchDataset(name) {
  try {
    const res = await fetch("/api/dataset/load", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name: name })
    });
    const data = await res.json();
    if (data.status === "success") {
      showToast(`Loaded ${name.toUpperCase()} dataset (${data.parcels_count} parcels, ${data.locations_count} locations).`, "success");
      await loadSystemState();
    }
  } catch (err) {
    showToast("Dataset switch error: " + err.message, "error");
  }
}

// Render Viva Accordion
function renderVivaAccordion() {
  const container = document.getElementById("vivaQuestionsList");
  if (!container) return;
  container.innerHTML = "";

  VIVA_QUESTIONS.forEach((item, idx) => {
    const div = document.createElement("div");
    div.className = "viva-item";
    div.innerHTML = `
      <div class="viva-question" onclick="toggleViva(${idx})">
        <span>${item.q}</span>
        <span id="vivaIcon-${idx}">▼</span>
      </div>
      <div id="vivaAns-${idx}" class="viva-answer hidden">
        ${item.a}
      </div>
    `;
    container.appendChild(div);
  });
}

function toggleViva(idx) {
  const ans = document.getElementById(`vivaAns-${idx}`);
  const icon = document.getElementById(`vivaIcon-${idx}`);
  if (ans.classList.contains("hidden")) {
    ans.classList.remove("hidden");
    icon.innerText = "▲";
  } else {
    ans.classList.add("hidden");
    icon.innerText = "▼";
  }
}

function switchLearningModule(modId) {
  document.querySelectorAll(".learning-content").forEach(m => m.classList.remove("active"));
  const target = document.getElementById(modId);
  if (target) target.classList.add("active");
}

// Modal and Form Actions
function openAddParcelModal() { document.getElementById("addParcelModal").classList.add("active"); }
function openAddLocationModal() { document.getElementById("addLocationModal").classList.add("active"); }
function openAddRoadModal() { document.getElementById("addRoadModal").classList.add("active"); }
function openGenerateModal() { document.getElementById("generateModal").classList.add("active"); }
function closeModal(id) { document.getElementById(id).classList.remove("active"); }

function openChartZoom(src) {
  document.getElementById("modalChartImg").src = src;
  document.getElementById("chartModal").classList.add("active");
}

async function submitAddParcel(e) {
  e.preventDefault();
  const parcel = {
    parcel_id: document.getElementById("addPid").value,
    customer_name: document.getElementById("addCustomer").value,
    destination: document.getElementById("addDestination").value,
    weight: parseInt(document.getElementById("addWeight").value),
    deadline: parseInt(document.getElementById("addDeadline").value),
    priority: parseInt(document.getElementById("addPriority").value),
    value: parseFloat(document.getElementById("addValue").value)
  };
  try {
    const res = await fetch("/api/parcels/add", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(parcel)
    });
    const data = await res.json();
    if (data.status === "success") {
      closeModal("addParcelModal");
      showToast(`Parcel ${parcel.parcel_id} added.`, "success");
      loadSystemState();
    }
  } catch (err) {
    showToast("Error adding parcel: " + err.message, "error");
  }
}

async function deleteParcel(pid) {
  if (!confirm(`Delete parcel ${pid}?`)) return;
  try {
    const res = await fetch("/api/parcels/delete", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ parcel_id: pid })
    });
    const data = await res.json();
    if (data.status === "success") {
      showToast(`Parcel ${pid} deleted.`, "success");
      loadSystemState();
    }
  } catch (err) {
    showToast("Delete error: " + err.message, "error");
  }
}

async function submitAddLocation(e) {
  e.preventDefault();
  const loc = {
    id: document.getElementById("addLocId").value,
    name: document.getElementById("addLocName").value,
    x: parseFloat(document.getElementById("addLocX").value),
    y: parseFloat(document.getElementById("addLocY").value)
  };
  try {
    const res = await fetch("/api/network/location/add", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(loc)
    });
    const data = await res.json();
    if (data.status === "success") {
      closeModal("addLocationModal");
      showToast(`Location ${loc.id} added.`, "success");
      loadSystemState();
    }
  } catch (err) {
    showToast("Add location error: " + err.message, "error");
  }
}

async function submitAddRoad(e) {
  e.preventDefault();
  const road = {
    from: document.getElementById("roadFromSelect").value,
    to: document.getElementById("roadToSelect").value,
    distance: parseFloat(document.getElementById("roadDistanceInput").value)
  };
  try {
    const res = await fetch("/api/network/road/add", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(road)
    });
    const data = await res.json();
    if (data.status === "success") {
      closeModal("addRoadModal");
      showToast(`Road between ${road.from} and ${road.to} added.`, "success");
      loadSystemState();
    }
  } catch (err) {
    showToast("Add road error: " + err.message, "error");
  }
}

async function submitGenerateDataset(e) {
  e.preventDefault();
  const pCount = parseInt(document.getElementById("genParcelsCount").value);
  const lCount = parseInt(document.getElementById("genLocationsCount").value);
  const seed = parseInt(document.getElementById("genSeed").value);
  try {
    const res = await fetch("/api/dataset/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ parcels: pCount, locations: lCount, seed: seed })
    });
    const data = await res.json();
    if (data.status === "success") {
      closeModal("generateModal");
      showToast(data.message, "success");
      loadSystemState();
    }
  } catch (err) {
    showToast("Generation error: " + err.message, "error");
  }
}

// Toast notification helper
function showToast(msg, type = "info") {
  const container = document.getElementById("toastContainer");
  const toast = document.createElement("div");
  toast.className = `toast toast-${type}`;
  toast.innerText = msg;
  container.appendChild(toast);
  setTimeout(() => { toast.remove(); }, 4000);
}
