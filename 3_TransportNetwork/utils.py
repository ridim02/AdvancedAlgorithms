def format_path(path):
    return " -> ".join(station.title() for station in path)
