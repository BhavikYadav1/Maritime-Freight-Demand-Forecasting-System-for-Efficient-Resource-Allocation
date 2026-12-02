# Intelligent Courier Planning System — Capstone Report

## Abstract
This project presents a prototype courier-planning application. Given parcel records, a vehicle capacity, and a road-network graph, the application prioritizes deliveries, selects parcels under a weight constraint, computes shortest paths, and generates an approximate multi-stop tour.

## Problem statement
A courier operation must decide which parcels should receive attention first, which parcels fit into a vehicle while maximizing a defined value score, and how to travel between delivery locations efficiently. These tasks are represented with sorting, dynamic programming, and graph algorithms.

## Objectives
1. Rank parcels by urgency, deadline, and value.
2. Maximize selected parcel value without exceeding vehicle capacity.
3. Find shortest paths from a chosen start node.
4. Construct a practical approximate tour through all locations.
5. Measure and compare algorithm runtime.

## System design
The system has two layers:
- **Interface layer:** `main.py` uses Streamlit to accept/edit parcel data and display results.
- **Algorithm layer:** `algorithms.py` contains independent functions that can be tested without the interface.

### Workflow
1. User enters parcel details and vehicle capacity.
2. Sorting produces a priority queue.
3. 0/1 Knapsack selects a feasible high-value parcel subset.
4. Dijkstra computes shortest paths from the selected starting location.
5. Nearest Neighbour creates an approximate tour visiting all graph nodes.
6. Results are displayed in tables and a route sequence.

## Algorithms and complexity
| Component | Algorithm | Purpose | Time complexity |
|---|---|---|---|
| Parcel priority | Comparison sorting | Rank parcels | O(n log n) |
| Package selection | 0/1 Knapsack DP | Maximize value under capacity | O(nC) |
| Shortest path | Dijkstra with heap | Shortest paths from source | O((V+E) log V) |
| Approximate tour | Nearest Neighbour | Visit all locations heuristically | O(V²) |

Here n is the number of parcels, C is integer capacity, V is number of graph vertices, and E is number of graph edges.

## Implementation details
### Parcel sorting
Urgency is ordered High, Medium, Low. Within an urgency level, earlier deadlines come first; if deadlines match, higher value comes first.

### Dynamic programming
The DP table stores the best total value achievable using the first i parcels and capacity c. Each parcel is either selected once or skipped. Backtracking identifies the selected parcels.

### Dijkstra
A min-priority queue repeatedly expands the currently closest unvisited node. The predecessor map reconstructs each shortest path. All edge weights must be non-negative.

### Approximation
Nearest Neighbour repeatedly visits the closest unvisited adjacent location. It returns to the starting point when a return edge exists. It is fast and simple, but it does not guarantee an optimal tour.

## Sample data
The app includes six illustrative parcels and a five-location road graph. These records are for demonstration only and should be replaced or supplemented with the actual lab datasets where required.

## Testing
Run:
```bash
python -m unittest -v
```
The tests cover priority ordering, knapsack selection, Dijkstra path reconstruction, and approximate-tour construction.

## Runtime analysis
Run `python benchmark.py` on the submission computer. It writes measured results to `benchmark_results.csv`. The included runtime chart is illustrative, not a claim about measured performance on every machine. Re-run the benchmark and replace the chart with your measured output before final submission.

## Conclusion
The prototype demonstrates how sorting, dynamic programming, graph shortest paths, and approximation can be combined in a single courier-planning workflow. The modular design allows each algorithm to be independently tested and improved.

## Future scope
- Integrate real geocoded addresses and live traffic.
- Add delivery time windows and vehicle fleets.
- Store parcel and route data in a database.
- Compare additional sorting and shortest-path implementations.
- Compare Nearest Neighbour with other TSP heuristics and report route-quality ratios.
