from dijkstra import dijkstra


def find_routes(graph, start, end):
    cheapest_cost, cheapest_path = dijkstra(graph, start, end, mode="cost")
    fastest_time, fastest_path = dijkstra(graph, start, end, mode="time")

    return {
        "cheapest": {"cost": cheapest_cost, "path": cheapest_path},
        "fastest": {"time": fastest_time, "path": fastest_path},
    }
