"""
Module 2: Optimal Package Selection using 0/1 Knapsack (Dynamic Programming)
Algorithm: Tabulation (Bottom-Up 2D Dynamic Programming)
Time Complexity: O(n * W)
Space Complexity: O(n * W)
Where n = number of parcels, W = vehicle capacity (integer).
"""

from typing import List, Dict, Any, Tuple


def knapsack_01_dp(parcels: List[Dict[str, Any]], capacity: int) -> Dict[str, Any]:
    """
    Solves the 0/1 Knapsack problem for parcel selection using Dynamic Programming.
    
    Args:
        parcels: List of parcel dicts, each with 'parcel_id', 'weight', and 'value' (or 'delivery_value').
        capacity: Maximum weight capacity of courier vehicle (integer).
        
    Returns:
        Dict containing:
            - max_value: Maximum total value achievable within capacity
            - selected_parcels: List of selected parcel dicts
            - rejected_parcels: List of rejected parcel dicts
            - total_weight: Sum of weights of selected parcels
            - remaining_capacity: capacity - total_weight
            - dp_table: 2D table representing DP states dp[i][w]
            - backtracking_steps: Step-by-step trace of how selected items were identified
            - explanation: Step-by-step explanation of state transitions
    """
    n = len(parcels)
    if n == 0 or capacity <= 0:
        return {
            "max_value": 0,
            "selected_parcels": [],
            "rejected_parcels": list(parcels),
            "total_weight": 0,
            "remaining_capacity": max(0, capacity),
            "dp_table": [[0] * (max(0, capacity) + 1)],
            "backtracking_steps": ["Capacity is 0 or no parcels available."],
            "explanation": "No parcels could be packed because vehicle capacity is zero or parcel list is empty."
        }
        
    # Extract weights and values safely
    weights = [int(p.get("weight", 0)) for p in parcels]
    values = [float(p.get("value", p.get("delivery_value", 0))) for p in parcels]
    
    # Initialize 2D DP table: (n + 1) rows x (capacity + 1) columns
    # dp[i][w] represents the max value obtainable using a subset of the first i parcels with weight limit w
    dp = [[0.0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    # Build DP table in bottom-up manner
    for i in range(1, n + 1):
        wt = weights[i - 1]
        val = values[i - 1]
        for w in range(capacity + 1):
            if wt <= w:
                # Choice 1: Exclude parcel i-1 -> dp[i-1][w]
                # Choice 2: Include parcel i-1 -> val + dp[i-1][w - wt]
                dp[i][w] = max(dp[i - 1][w], val + dp[i - 1][w - wt])
            else:
                # Parcel i-1 is heavier than current capacity w -> must exclude
                dp[i][w] = dp[i - 1][w]
                
    max_value = dp[n][capacity]
    
    # Backtrack to identify selected parcels
    selected_parcels, rejected_parcels, backtracking_steps = reconstruct_knapsack_solution(
        parcels, weights, values, dp, capacity
    )
    
    total_weight = sum(int(p.get("weight", 0)) for p in selected_parcels)
    remaining_capacity = capacity - total_weight
    
    explanation = (
        f"DP Table constructed with dimension ({n + 1} x {capacity + 1}). "
        f"Recurrence relation applied: dp[i][w] = max(dp[i-1][w], value[i-1] + dp[i-1][w - weight[i-1]]) "
        f"when weight[i-1] <= w, else dp[i-1][w]. "
        f"Optimal delivery value achieved: {max_value:.2f} with total weight {total_weight} kg."
    )
    
    # Format a friendly table snapshot if capacity is large
    # If capacity is > 30, generate a compact representation for UI serialization
    serializable_dp = []
    if capacity <= 40 and n <= 25:
        serializable_dp = [[round(cell, 2) for cell in row] for row in dp]
    else:
        # Sample columns for large tables
        step = max(1, capacity // 20)
        sample_cols = list(range(0, capacity + 1, step))
        if capacity not in sample_cols:
            sample_cols.append(capacity)
        serializable_dp = [
            [round(row[c], 2) for c in sample_cols]
            for row in dp
        ]

    return {
        "max_value": round(max_value, 2),
        "selected_parcels": selected_parcels,
        "rejected_parcels": rejected_parcels,
        "total_weight": total_weight,
        "remaining_capacity": remaining_capacity,
        "dp_table": serializable_dp,
        "dp_dimensions": {"rows": n + 1, "cols": capacity + 1},
        "backtracking_steps": backtracking_steps,
        "explanation": explanation
    }


def reconstruct_knapsack_solution(
    parcels: List[Dict[str, Any]],
    weights: List[int],
    values: List[float],
    dp: List[List[float]],
    capacity: int
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[str]]:
    """
    Backtracks through the populated DP table from dp[n][capacity] to dp[0][0]
    to identify exactly which parcels were selected to achieve the optimal value.
    """
    selected_indices = set()
    backtracking_steps = []
    
    curr_w = capacity
    n = len(parcels)
    
    for i in range(n, 0, -1):
        pid = parcels[i - 1].get("parcel_id", f"P{i}")
        wt = weights[i - 1]
        val = values[i - 1]
        
        # If the value came from dp[i-1][curr_w], the item was NOT included
        if abs(dp[i][curr_w] - dp[i - 1][curr_w]) > 1e-6:
            # Item was included
            selected_indices.add(i - 1)
            backtracking_steps.append(
                f"Step {n - i + 1}: Parcel '{pid}' (Weight: {wt}kg, Value: ₹{val:.2f}) was SELECTED. "
                f"State moved from (i={i}, w={curr_w}) to (i={i-1}, w={curr_w - wt})."
            )
            curr_w -= wt
        else:
            backtracking_steps.append(
                f"Step {n - i + 1}: Parcel '{pid}' was REJECTED. "
                f"Value dp[{i}][{curr_w}] equals dp[{i-1}][{curr_w}]."
            )
            
    selected_parcels = [parcels[i] for i in range(n) if i in selected_indices]
    rejected_parcels = [parcels[i] for i in range(n) if i not in selected_indices]
    
    return selected_parcels, rejected_parcels, backtracking_steps
