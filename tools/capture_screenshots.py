"""
Screenshot Capture Tool
Automates headless browser captures of all dashboard views for academic report documentation.
"""

import subprocess
import time
import os
import sys
import threading
import urllib.request

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app import app

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
SCREENSHOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "documentation", "screenshots"))


def run_flask():
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)


def wait_for_server(url="http://127.0.0.1:5000/", timeout=20):
    start = time.time()
    while time.time() - start < timeout:
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=2) as response:
                if response.status == 200:
                    return True
        except Exception:
            time.sleep(0.8)
    return False


def capture_all():
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    
    # Start Flask server in background thread
    server_thread = threading.Thread(target=run_flask, daemon=True)
    server_thread.start()
    
    print("[+] Waiting for local Flask server to start...")
    if not wait_for_server():
        print("[-] Failed to connect to Flask server.")
        return False
        
    print("[+] Flask server active. Capturing dashboard views via Chrome Headless...")
    
    views = [
        ("01_dashboard_overview.png", "http://127.0.0.1:5000/#page-overview"),
        ("02_parcel_prioritization.png", "http://127.0.0.1:5000/#page-parcels"),
        ("03_knapsack_packing.png", "http://127.0.0.1:5000/#page-knapsack"),
        ("04_dijkstra_shortest_path.png", "http://127.0.0.1:5000/#page-network"),
        ("05_tsp_route_optimization.png", "http://127.0.0.1:5000/#page-route"),
        ("06_performance_charts.png", "http://127.0.0.1:5000/#page-benchmarks"),
        ("07_learning_center_viva.png", "http://127.0.0.1:5000/#page-learning")
    ]
    
    for filename, url in views:
        output_path = os.path.join(SCREENSHOT_DIR, filename)
        cmd = [
            CHROME_PATH,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--screenshot={output_path}",
            "--window-size=1280,850",
            "--virtual-time-budget=2500",
            url
        ]
        print(f"  -> Capturing {filename}...")
        try:
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"     [✓] Saved {filename}")
        except Exception as e:
            print(f"     [-] Error capturing {filename}: {e}")
            
    print(f"\n[+] All screenshots saved to: {SCREENSHOT_DIR}")
    return True


if __name__ == "__main__":
    capture_all()
