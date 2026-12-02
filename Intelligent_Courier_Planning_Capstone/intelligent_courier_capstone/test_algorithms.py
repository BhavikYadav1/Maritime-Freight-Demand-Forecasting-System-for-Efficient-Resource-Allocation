import unittest
from algorithms import (prioritize_parcels, knapsack_select, dijkstra,
                        reconstruct_path, nearest_neighbour_tour, build_demo_graph)

class TestCourierAlgorithms(unittest.TestCase):
    def test_priority_sort(self):
        data = [
            {"parcel_id":"a","urgency":"low","deadline_hours":1,"value":10},
            {"parcel_id":"b","urgency":"high","deadline_hours":5,"value":10},
            {"parcel_id":"c","urgency":"high","deadline_hours":2,"value":10},
        ]
        self.assertEqual([p["parcel_id"] for p in prioritize_parcels(data)], ["c","b","a"])

    def test_knapsack(self):
        data = [{"parcel_id":"a","weight":4,"value":40},
                {"parcel_id":"b","weight":3,"value":50},
                {"parcel_id":"c","weight":2,"value":30}]
        selected, value, weight = knapsack_select(data, 5)
        self.assertEqual(value, 80)
        self.assertEqual(weight, 5)

    def test_dijkstra_path(self):
        graph = build_demo_graph()
        dist, prev = dijkstra(graph, "Warehouse")
        self.assertEqual(dist["North Hub"], 5)
        self.assertEqual(reconstruct_path(prev, "Warehouse", "North Hub"),
                         ["Warehouse","North Hub"])

    def test_approximate_tour(self):
        route, distance = nearest_neighbour_tour(build_demo_graph(), "Warehouse")
        self.assertEqual(route[0], "Warehouse")
        self.assertEqual(route[-1], "Warehouse")
        self.assertGreater(distance, 0)

if __name__ == "__main__":
    unittest.main()
