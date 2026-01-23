def dijkstra(graph, start, end, mode="cost"):
    """
    mode = 'cost' or 'time'
    """
    distances = {}
    previous = {}
    visited = []

    # Initialize distances
    for station in graph:
        distances[station] = float("inf")
        previous[station] = None

    distances[start] = 0

    while True:
        current_station = None
        smallest_distance = float("inf")

        # Find unvisited station with smallest distance
        for station in distances:
            if station not in visited and distances[station] < smallest_distance:
                smallest_distance = distances[station]
                current_station = station

        if current_station is None:
            break

        if current_station == end:
            break

        visited.append(current_station)

        # Update neighbours
        for neighbour, cost, time in graph[current_station]:
            if neighbour in visited:
                continue

            weight = cost if mode == "cost" else time
            new_distance = distances[current_station] + weight

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = current_station

    path = []
    current = end

    while current is not None:
        path.insert(0, current)
        current = previous[current]

    return distances[end], path
