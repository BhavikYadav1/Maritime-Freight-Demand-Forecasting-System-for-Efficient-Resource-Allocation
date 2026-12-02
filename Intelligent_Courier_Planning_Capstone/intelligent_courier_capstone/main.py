"""Streamlit interface for the Intelligent Courier Planning System."""
import streamlit as st
import pandas as pd
from algorithms import (prioritize_parcels, knapsack_select, build_demo_graph,
                        dijkstra, reconstruct_path, nearest_neighbour_tour)

st.set_page_config(page_title="Intelligent Courier Planner", page_icon="📦", layout="wide")
st.title("📦 Intelligent Courier Planning System")
st.caption("Capstone prototype | Parcel prioritization • Package optimization • Route planning")

DEFAULT = pd.DataFrame([
    {"parcel_id":"P101","destination":"North Hub","weight":4,"value":90,"urgency":"High","deadline_hours":3},
    {"parcel_id":"P102","destination":"East Hub","weight":6,"value":120,"urgency":"Medium","deadline_hours":8},
    {"parcel_id":"P103","destination":"South Hub","weight":5,"value":100,"urgency":"High","deadline_hours":5},
    {"parcel_id":"P104","destination":"West Hub","weight":3,"value":60,"urgency":"Low","deadline_hours":18},
    {"parcel_id":"P105","destination":"North Hub","weight":2,"value":55,"urgency":"Medium","deadline_hours":6},
    {"parcel_id":"P106","destination":"East Hub","weight":7,"value":140,"urgency":"High","deadline_hours":2},
])
st.markdown("Use the sample parcels or edit the table. Weights and capacity are in kg; values are illustrative priority scores.")
edited = st.data_editor(DEFAULT, num_rows="dynamic", use_container_width=True, key="parcels")
capacity = st.slider("Vehicle capacity (kg)", min_value=1, max_value=50, value=15)
start = st.selectbox("Starting location", ["Warehouse", "North Hub", "East Hub", "South Hub", "West Hub"])

if st.button("Generate courier plan", type="primary", use_container_width=True):
    try:
        parcels = edited.to_dict(orient="records")
        for p in parcels:
            p["urgency"] = str(p["urgency"]).lower()
            p["weight"] = float(p["weight"])
            p["value"] = float(p["value"])
            p["deadline_hours"] = int(p["deadline_hours"])
        ranked = prioritize_parcels(parcels)
        selected, value, used = knapsack_select(ranked, capacity)
        graph = build_demo_graph()
        distances, previous = dijkstra(graph, start)
        st.subheader("1. Parcel priority queue")
        st.dataframe(pd.DataFrame(ranked), use_container_width=True, hide_index=True)
        st.subheader("2. Optimized package selection (0/1 Knapsack)")
        c1,c2,c3 = st.columns(3)
        c1.metric("Selected parcels", len(selected))
        c2.metric("Capacity used", f"{used:g} / {capacity} kg")
        c3.metric("Total value score", f"{value:g}")
        st.dataframe(pd.DataFrame(selected) if selected else pd.DataFrame(columns=edited.columns), use_container_width=True, hide_index=True)
        st.subheader("3. Shortest route from selected starting point (Dijkstra)")
        rows = []
        for destination, distance in distances.items():
            if destination != start:
                path = reconstruct_path(previous, start, destination)
                rows.append({"Destination":destination, "Distance (km)":distance if distance != float("inf") else "Unreachable", "Path":" → ".join(path) if path else "No path"})
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        st.subheader("4. Approximate multi-stop tour (Nearest Neighbour)")
        tour, tour_distance = nearest_neighbour_tour(graph, start)
        st.success(" → ".join(tour) + f"   |   Approximate tour distance: {tour_distance:g} km")
        st.info("The route graph is a small illustrative road network. Replace its edges in algorithms.py with real map distances for a real deployment.")
    except Exception as exc:
        st.error(f"Please check the input data: {exc}")

with st.expander("Algorithm notes"):
    st.write("**Sorting:** O(n log n) comparison sort. **Knapsack DP:** O(n × C) time and O(n × C) space, where C is integer vehicle capacity. **Dijkstra:** O((V + E) log V) with a heap. **Nearest Neighbour:** O(V²) for this adjacency-list implementation.")
