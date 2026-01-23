import csv
from collections import defaultdict


def load_graph_from_csv(filepath):
    """
    Loads railway network from CSV into a graph.
    Graph format:
    {
        station: [(neighbor, cost, time), ...]
    }
    """
    graph = defaultdict(list)

    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # skip header

        for u, v, cost, time in reader:
            u = u.strip().lower()
            v = v.strip().lower()

            cost = float(cost)
            time = float(time)

            # Undirected graph
            graph[u].append((v, cost, time))
            graph[v].append((u, cost, time))

    return graph
