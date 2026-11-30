"""
Dataset Generator Utility
Generates realistic, consistent delivery network datasets for Mini-Courier Planner.
Used for academic demonstrations, university viva testing, and performance benchmarking.
"""

import json
import random
import math
from typing import Dict, Any, List

# Realistic delivery hubs around K.R. Mangalam University / Gurgaon NCR Region
REALISTIC_LOCATIONS = [
    "Depot (Central Hub)",
    "Sector 14 Market",
    "Cyber City Phase 2",
    "Golf Course Road",
    "Sohna Road Tech Park",
    "Rajiv Chowk Junction",
    "Sector 29 Commercial Hub",
    "Subhash Chowk",
    "Udyog Vihar Phase 4",
    "MG Road Metro",
    "South City 1",
    "DLF Phase 5",
    "Palam Vihar",
    "Sector 56 Terminal",
    "Sushant Lok 1",
    "Badshahpur City Center",
    "Sector 45 Institutional",
    "Hero Honda Chowk",
    "Manesar IMT Gate 1",
    "K.R. Mangalam University Campus"
]

CUSTOMER_NAMES = [
    "Aarav Sharma", "Diya Patel", "Rohan Gupta", "Ananya Verma", "Kabir Singh",
    "Isha Malhotra", "Aditya Nair", "Sneha Rao", "Rishi Kapoor", "Meera Joshi",
    "Vikram Mehta", "Tanvi Desai", "Arjun Reddy", "Pooja Hegde", "Siddharth Jain",
    "Kavya Iyer", "Karan Singhania", "Rhea Pillai", "Devansh Sen", "Simran Kaur"
]


def generate_dataset(num_parcels: int, num_locations: int, seed: int = 42) -> Dict[str, Any]:
    """
    Generates a consistent courier dataset with connected graph and parcels.
    """
    random.seed(seed)
    
    # Generate locations
    loc_names = REALISTIC_LOCATIONS[:min(num_locations, len(REALISTIC_LOCATIONS))]
    while len(loc_names) < num_locations:
        loc_names.append(f"Sector {len(loc_names) * 3 + 4} Hub")
        
    locations = []
    # Assign coordinates for visual layout in a ring/grid pattern
    radius = 300.0
    center_x = 450.0
    center_y = 300.0
    
    locations.append({
        "id": "Depot",
        "name": "Depot (Central Hub)",
        "x": center_x,
        "y": center_y,
        "type": "depot"
    })
    
    for i in range(1, num_locations):
        angle = (2 * math.pi * (i - 1)) / (num_locations - 1)
        r = radius * (0.6 + 0.4 * (i % 2))
        x = round(center_x + r * math.cos(angle), 1)
        y = round(center_y + r * math.sin(angle), 1)
        locations.append({
            "id": f"LOC_{i:02d}",
            "name": loc_names[i] if i < len(loc_names) else f"Sector {i} Hub",
            "x": x,
            "y": y,
            "type": "customer"
        })
        
    # Generate roads (edges) ensuring connectivity
    roads = []
    # Step 1: Connect Depot to several outer nodes
    depot_connections = min(max(3, num_locations // 3), num_locations - 1)
    for i in range(1, depot_connections + 1):
        dist = round(random.uniform(3.5, 9.0), 1)
        roads.append({"from": "Depot", "to": locations[i]["id"], "distance": dist})
        
    # Step 2: Form a spanning cycle among customer nodes
    for i in range(1, num_locations):
        next_i = (i % (num_locations - 1)) + 1
        dist = round(random.uniform(2.0, 7.5), 1)
        roads.append({"from": locations[i]["id"], "to": locations[next_i]["id"], "distance": dist})
        
    # Step 3: Add cross chords for richer multi-path shortest routes
    extra_edges_count = max(2, num_locations // 2)
    for _ in range(extra_edges_count):
        u_idx = random.randint(1, num_locations - 1)
        v_idx = random.randint(1, num_locations - 1)
        if u_idx != v_idx:
            u_id = locations[u_idx]["id"]
            v_id = locations[v_idx]["id"]
            # Avoid duplicate
            existing = any(
                (r["from"] == u_id and r["to"] == v_id) or (r["from"] == v_id and r["to"] == u_id)
                for r in roads
            )
            if not existing:
                dist = round(random.uniform(4.0, 12.0), 1)
                roads.append({"from": u_id, "to": v_id, "distance": dist})
                
    # Generate Parcels
    parcels = []
    customer_loc_ids = [loc["id"] for loc in locations if loc["type"] == "customer"]
    
    for i in range(1, num_parcels + 1):
        pid = f"P{i:03d}"
        cust = random.choice(CUSTOMER_NAMES)
        dest = random.choice(customer_loc_ids)
        weight = random.randint(1, 12)  # kg
        deadline = random.randint(9, 21)  # 9:00 AM to 9:00 PM
        priority = random.choices([1, 2, 3, 4, 5], weights=[0.15, 0.25, 0.35, 0.15, 0.10])[0]
        # Delivery value roughly correlated with weight and priority
        base_value = weight * random.uniform(15.0, 30.0) + priority * random.uniform(20.0, 50.0)
        value = round(base_value, 2)
        
        parcels.append({
            "parcel_id": pid,
            "customer_name": f"{cust}",
            "destination": dest,
            "weight": weight,
            "deadline": deadline,
            "priority": priority,
            "value": value
        })
        
    return {
        "metadata": {
            "name": f"Courier Dataset ({num_parcels} parcels, {num_locations} locations)",
            "parcels_count": num_parcels,
            "locations_count": num_locations,
            "depot_id": "Depot"
        },
        "locations": locations,
        "roads": roads,
        "parcels": parcels
    }


def create_standard_datasets():
    """Builds and writes small, medium, and large datasets."""
    # Small Dataset: 10 parcels, 5 locations (ideal for viva demonstrations)
    small_data = generate_dataset(num_parcels=10, num_locations=5, seed=101)
    with open("datasets/small_dataset.json", "w", encoding="utf-8") as f:
        json.dump(small_data, f, indent=2)
    print("Created datasets/small_dataset.json (10 parcels, 5 locations)")

    # Medium Dataset: 100 parcels, 20 locations
    medium_data = generate_dataset(num_parcels=100, num_locations=20, seed=202)
    with open("datasets/medium_dataset.json", "w", encoding="utf-8") as f:
        json.dump(medium_data, f, indent=2)
    print("Created datasets/medium_dataset.json (100 parcels, 20 locations)")

    # Large Dataset: 500 parcels, 50 locations
    large_data = generate_dataset(num_parcels=500, num_locations=50, seed=303)
    with open("datasets/large_dataset.json", "w", encoding="utf-8") as f:
        json.dump(large_data, f, indent=2)
    print("Created datasets/large_dataset.json (500 parcels, 50 locations)")


if __name__ == "__main__":
    create_standard_datasets()
