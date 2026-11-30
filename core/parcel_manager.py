"""
Core Parcel Manager
Manages in-memory collection of parcels, parcel validation, and sorting operations.
"""

from typing import List, Dict, Any, Optional, Tuple
import json
from algorithms.merge_sort import merge_sort_parcels


class ParcelManager:
    """
    Manages parcel lifecycle and prioritization using manual Merge Sort.
    """

    def __init__(self, initial_parcels: Optional[List[Dict[str, Any]]] = None):
        self._parcels: Dict[str, Dict[str, Any]] = {}
        if initial_parcels:
            for p in initial_parcels:
                self.add_parcel(p)

    def add_parcel(self, parcel: Dict[str, Any]) -> Dict[str, Any]:
        """
        Adds a new parcel or updates an existing one if ID matches.
        Validates required fields and assigns sensible defaults.
        """
        pid = str(parcel.get("parcel_id") or f"P{len(self._parcels) + 101}")
        clean_parcel = {
            "parcel_id": pid,
            "customer_name": str(parcel.get("customer_name") or "Valued Customer"),
            "destination": str(parcel.get("destination") or "Central"),
            "weight": max(1, int(parcel.get("weight", 1))),
            "deadline": int(parcel.get("deadline", 18)),  # 24-hr format (e.g. 10 = 10:00 AM)
            "priority": max(1, min(5, int(parcel.get("priority", 3)))),  # 1 (Low) to 5 (Critical)
            "value": round(float(parcel.get("value", parcel.get("delivery_value", 50.0))), 2)
        }
        self._parcels[pid] = clean_parcel
        return clean_parcel

    def edit_parcel(self, parcel_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Updates fields of an existing parcel."""
        if parcel_id not in self._parcels:
            return None
        parcel = self._parcels[parcel_id]
        if "customer_name" in updates:
            parcel["customer_name"] = str(updates["customer_name"])
        if "destination" in updates:
            parcel["destination"] = str(updates["destination"])
        if "weight" in updates:
            parcel["weight"] = max(1, int(updates["weight"]))
        if "deadline" in updates:
            parcel["deadline"] = int(updates["deadline"])
        if "priority" in updates:
            parcel["priority"] = max(1, min(5, int(updates["priority"])))
        if "value" in updates:
            parcel["value"] = round(float(updates["value"]), 2)
        return parcel

    def delete_parcel(self, parcel_id: str) -> bool:
        """Deletes a parcel by ID."""
        if parcel_id in self._parcels:
            del self._parcels[parcel_id]
            return True
        return False

    def get_parcel(self, parcel_id: str) -> Optional[Dict[str, Any]]:
        """Returns a single parcel by ID."""
        return self._parcels.get(parcel_id)

    def get_all_parcels(self) -> List[Dict[str, Any]]:
        """Returns all parcels as a list."""
        return list(self._parcels.values())

    def clear(self) -> None:
        """Clears all parcels."""
        self._parcels.clear()

    def get_sorted_parcels(self, record_trace: bool = True) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        """
        Returns parcels sorted by:
        1. Priority (Higher first: 5 -> 1)
        2. Delivery Deadline (Earlier first: 9 -> 20)
        Using manual Merge Sort.
        """
        parcels_list = self.get_all_parcels()
        return merge_sort_parcels(parcels_list, record_trace=record_trace)

    def load_from_json(self, file_path: str) -> int:
        """Loads parcels from a JSON file."""
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            parcels = data.get("parcels", [])
            for p in parcels:
                self.add_parcel(p)
        return len(parcels)

    def count(self) -> int:
        return len(self._parcels)
