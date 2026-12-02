"""Core algorithms for the Intelligent Courier Planning System.

All distances and package weights are illustrative input data. The algorithms
are intentionally kept separate from the user interface for easy testing.
"""
from __future__ import annotations
import heapq
from typing import Dict, List, Tuple, Any

def prioritize_parcels(parcels: List[dict]) -> List[dict]:
    """Sort by urgency (high first), deadline (early first), then value (high first)."""
    urgency_rank = {"high": 0, "medium": 1, "low": 2}
    return sorted(
        parcels,
        key=lambda p: (
            urgency_rank.get(str(p.get("urgency", "low")).lower(), 2),
            int(p.get("deadline_hours", 999999)),
            -float(p.get("value", 0)),
        ),
    )

def knapsack_select(parcels: List[dict], capacity: float) -> Tuple[List[dict], float, float]:
    """0/1 Knapsack DP. Returns selected parcels, total value and used weight."""
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")
    cap = int(round(capacity))
    weights = [int(round(float(p["weight"]))) for p in parcels]
    values = [int(round(float(p["value"]))) for p in parcels]
    if any(w < 0 for w in weights):
        raise ValueError("Parcel weights cannot be negative.")
    n = len(parcels)
    dp = [[0] * (cap + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i-1], values[i-1]
        for c in range(cap + 1):
            dp[i][c] = dp[i-1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i-1][c-w] + v)
    selected = []
    c = cap
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i-1][c]:
            selected.append(parcels[i-1])
            c -= weights[i-1]
    selected.reverse()
    used = sum(float(p["weight"]) for p in selected)
    total_value = sum(float(p["value"]) for p in selected)
    return selected, total_value, used

def dijkstra(graph: Dict[str, Dict[str, float]], start: str) -> Tuple[Dict[str, float], Dict[str, str]]:
    """Single-source shortest paths for a graph with non-negative edge weights."""
    if start not in graph:
        raise ValueError(f"Unknown start location: {start}")
    distances = {node: float("inf") for node in graph}
    previous = {}
    distances[start] = 0.0
    queue = [(0.0, start)]
    while queue:
        dist, node = heapq.heappop(queue)
        if dist != distances[node]:
            continue
        for neighbour, weight in graph[node].items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative distances.")
            candidate = dist + float(weight)
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                previous[neighbour] = node
                heapq.heappush(queue, (candidate, neighbour))
    return distances, previous

def reconstruct_path(previous: Dict[str, str], start: str, end: str) -> List[str]:
    if start == end:
        return [start]
    if end not in previous:
        return []
    path = [end]
    while path[-1] != start:
        parent = previous.get(path[-1])
        if parent is None:
            return []
        path.append(parent)
    return list(reversed(path))

def nearest_neighbour_tour(graph: Dict[str, Dict[str, float]], start: str) -> Tuple[List[str], float]:
    """Greedy approximate tour visiting every node and returning to start if possible."""
    if start not in graph:
        raise ValueError(f"Unknown start location: {start}")
    unvisited = set(graph) - {start}
    route = [start]
    total = 0.0
    current = start
    while unvisited:
        options = [(float(graph[current][n]), n) for n in unvisited if n in graph[current]]
        if not options:
            raise ValueError(f"Graph is disconnected: cannot reach {sorted(unvisited)} from {current}.")
        distance, nxt = min(options)
        total += distance
        route.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    if start in graph[current]:
        total += float(graph[current][start])
        route.append(start)
    else:
        # Return to the depot through the shortest available path when there
        # is no direct edge from the final stop to the start.
        return_distances, return_previous = dijkstra(graph, current)
        return_path = reconstruct_path(return_previous, current, start)
        if not return_path:
            raise ValueError("Graph has no return path to the starting location.")
        total += return_distances[start]
        route.extend(return_path[1:])
    return route, total

def build_demo_graph() -> Dict[str, Dict[str, float]]:
    """Undirected illustrative road-distance graph in kilometres."""
    edges = [
        ("Warehouse", "North Hub", 5), ("Warehouse", "East Hub", 7),
        ("Warehouse", "South Hub", 9), ("North Hub", "East Hub", 3),
        ("North Hub", "West Hub", 6), ("East Hub", "South Hub", 4),
        ("East Hub", "West Hub", 5), ("South Hub", "West Hub", 7),
    ]
    graph = {}
    for a, b, d in edges:
        graph.setdefault(a, {})[b] = d
        graph.setdefault(b, {})[a] = d
    return graph
