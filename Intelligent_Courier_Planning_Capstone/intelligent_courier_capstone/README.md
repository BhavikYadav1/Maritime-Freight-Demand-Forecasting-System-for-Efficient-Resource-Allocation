# Intelligent Courier Planning System

A Python capstone prototype that combines parcel sorting, 0/1 Knapsack dynamic programming, shortest-path graph search, and a greedy route approximation.

## 1. Features
- Prioritizes parcels by urgency, deadline, and value.
- Selects a high-value subset under a vehicle weight capacity using 0/1 Knapsack.
- Calculates shortest paths from a selected starting point using Dijkstra's algorithm.
- Produces an approximate multi-stop tour using Nearest Neighbour.
- Provides an editable Streamlit interface and sample parcel records.

## 2. Requirements
- Python 3.9 or newer
- pip

## 3. Setup and execution
Open a terminal in this project folder:

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies and start the app:
```bash
pip install -r requirements.txt
streamlit run main.py
```
Streamlit prints a local URL (normally http://localhost:8501). Open it in a browser.

## 4. Run tests
```bash
python -m unittest -v
```

## 5. Run benchmark
```bash
python benchmark.py
```
This creates `benchmark_results.csv`. Timings depend on the computer and should be measured on the machine used for the final submission.

## 6. Project structure
```text
intelligent_courier_capstone/
├── main.py
├── algorithms.py
├── benchmark.py
├── test_algorithms.py
├── requirements.txt
├── data/
│   └── sample_parcels.csv
└── docs/
    ├── project_report.md
    └── runtime_chart.png
```

## 7. Input data
The app starts with sample records. You can edit or add rows in the table. Weight is measured in kg, deadline in hours, and value is an illustrative score. The road graph is an illustrative undirected network defined in `build_demo_graph()` in `algorithms.py`.

## 8. Limitations and future work
- The sample road graph is not connected to live maps or traffic services.
- The greedy Nearest Neighbour tour is an approximation, not a guaranteed optimal travelling-salesperson solution.
- Knapsack uses integer-rounded weights and capacity; use a scaled unit (e.g. 0.1 kg units) if decimal precision is required.
- A production version should validate addresses, handle delivery time windows, persist orders, and use live road-network data.

## 9. Academic integrity / customization
This is a working starter prototype. Before submission, run it yourself, replace the illustrative dataset with your lab data, capture screenshots from your own run, and be ready to explain each algorithm. If your earlier labs used specific algorithm implementations, merge those implementations into `algorithms.py` rather than claiming this code is identical to them.
