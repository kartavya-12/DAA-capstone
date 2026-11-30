"""
Module 1: Parcel Prioritization using Merge Sort
Algorithm: Divide and Conquer Merge Sort
Time Complexity: O(n log n) in all cases (best, average, worst)
Space Complexity: O(n) auxiliary space for sub-arrays during merge
"""

from typing import List, Dict, Any, Tuple


def compare_parcels(p1: Dict[str, Any], p2: Dict[str, Any]) -> int:
    """
    Comparison logic for two parcels:
    1. Higher priority first (descending order of priority number: e.g., 5 > 1).
    2. Earlier deadline first when priorities are equal (ascending order: e.g., 9 < 17).
    
    Returns:
        < 0 if p1 should come before p2
        > 0 if p2 should come before p1
        0 if p1 and p2 have identical priority and deadline
    """
    priority1 = p1.get("priority", 1)
    priority2 = p2.get("priority", 1)
    
    if priority1 != priority2:
        # Higher priority comes first
        return -1 if priority1 > priority2 else 1
    
    # Priority equal -> compare deadline (earlier comes first)
    deadline1 = p1.get("deadline", 24)
    deadline2 = p2.get("deadline", 24)
    
    if deadline1 != deadline2:
        return -1 if deadline1 < deadline2 else 1
        
    # Tie-breaker: preserve stability or by parcel_id
    id1 = str(p1.get("parcel_id", ""))
    id2 = str(p2.get("parcel_id", ""))
    if id1 < id2:
        return -1
    elif id1 > id2:
        return 1
    return 0


def merge(left: List[Dict[str, Any]], right: List[Dict[str, Any]], 
          trace: List[Dict[str, Any]], depth: int) -> List[Dict[str, Any]]:
    """
    Merges two sorted lists 'left' and 'right' into a single sorted list.
    Demonstrates the combine step of Divide and Conquer.
    """
    result = []
    i = 0
    j = 0
    
    while i < len(left) and j < len(right):
        comp = compare_parcels(left[i], right[j])
        if comp <= 0:  # left[i] has higher or equal priority/earlier deadline
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    # Append any remaining elements
    while i < len(left):
        result.append(left[i])
        i += 1
        
    while j < len(right):
        result.append(right[j])
        j += 1
        
    if trace is not None and len(trace) < 50:  # Keep trace concise for UI display
        trace.append({
            "action": "merge",
            "depth": depth,
            "left_ids": [p.get("parcel_id") for p in left],
            "right_ids": [p.get("parcel_id") for p in right],
            "merged_ids": [p.get("parcel_id") for p in result]
        })
        
    return result


def _merge_sort_recursive(arr: List[Dict[str, Any]], trace: List[Dict[str, Any]], depth: int) -> List[Dict[str, Any]]:
    """
    Recursive helper for Merge Sort.
    Base case: list of length 0 or 1 is already sorted.
    Recursive step: divide at midpoint, recursively sort both halves, then merge.
    """
    if len(arr) <= 1:
        return list(arr)
        
    mid = len(arr) // 2
    left_part = arr[:mid]
    right_part = arr[mid:]
    
    if trace is not None and len(trace) < 50:
        trace.append({
            "action": "split",
            "depth": depth,
            "mid_index": mid,
            "left_ids": [p.get("parcel_id") for p in left_part],
            "right_ids": [p.get("parcel_id") for p in right_part]
        })
        
    sorted_left = _merge_sort_recursive(left_part, trace, depth + 1)
    sorted_right = _merge_sort_recursive(right_part, trace, depth + 1)
    
    return merge(sorted_left, sorted_right, trace, depth)


def merge_sort_parcels(parcels: List[Dict[str, Any]], record_trace: bool = True) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    Sorts a list of parcel dictionaries using manual Merge Sort.
    
    Args:
        parcels: List of parcel dictionaries.
        record_trace: Whether to capture intermediate split and merge steps.
        
    Returns:
        (sorted_parcels, trace_logs)
    """
    if not parcels:
        return [], []
        
    trace: List[Dict[str, Any]] = [] if record_trace else None
    sorted_parcels = _merge_sort_recursive(parcels, trace, depth=0)
    return sorted_parcels, (trace if trace is not None else [])
