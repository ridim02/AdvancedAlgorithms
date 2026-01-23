from graph_loader import load_graph_from_csv
from route_service import find_routes
from utils import format_path
import os


def main():
    os.chdir("../dataset/task1_3")
    datasetDir = os.getcwd()

    modulesFileName = "task1_3_data.csv"
    modulesDir = os.path.join(datasetDir, modulesFileName)

    graph = load_graph_from_csv(modulesDir)

    start = input("Enter departure station: ").strip().lower()
    end = input("Enter destination station: ").strip().lower()

    if start not in graph:
        print(f"Error: '{start}' not found in railway network.")
        return

    if end not in graph:
        print(f"Error: '{end}' not found in railway network.")
        return

    if start == end:
        print("You are already at the destination.")
        return

    results = find_routes(graph, start, end)

    print("\nCheapest Route:")
    print("Cost:", results["cheapest"]["cost"])
    print("Path:", format_path(results["cheapest"]["path"]))

    print("\nFastest Route:")
    print("Time:", results["fastest"]["time"])
    print("Path:", format_path(results["fastest"]["path"]))


if __name__ == "__main__":
    main()
