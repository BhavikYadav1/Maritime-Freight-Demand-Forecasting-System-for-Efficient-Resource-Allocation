"""Small reproducible timing experiment for the sorting and DP components."""
import random, time, csv
from algorithms import prioritize_parcels, knapsack_select

random.seed(7)
rows = []
for n in (50, 100, 200, 400, 800):
    parcels = []
    for i in range(n):
        parcels.append({
            "parcel_id": f"P{i}", "urgency": random.choice(["high","medium","low"]),
            "deadline_hours": random.randint(1,72), "weight": random.randint(1,10),
            "value": random.randint(10,200)
        })
    t0 = time.perf_counter()
    prioritize_parcels(parcels)
    sort_ms = (time.perf_counter()-t0)*1000
    # Keep capacity fixed so the DP benchmark remains practical.
    t0 = time.perf_counter()
    knapsack_select(parcels[:min(n,150)], 50)
    dp_ms = (time.perf_counter()-t0)*1000
    rows.append((n, sort_ms, dp_ms))
with open("benchmark_results.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["parcel_count","sorting_ms","knapsack_dp_ms"]); w.writerows(rows)
print("Saved benchmark_results.csv")
for row in rows: print(row)
