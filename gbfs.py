from heapq import heappush, heappop


def greedy_best_first_search(graph, heuristic, start, goal):
    frontier = []
    heappush(frontier, (heuristic[start], start))

    visited = set()
    parent = {start: None}

    while frontier:
        _, current = heappop(frontier)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for neighbor in graph.get(current, []):
            if neighbor not in visited and neighbor not in parent:
                parent[neighbor] = current
                heappush(frontier, (heuristic[neighbor], neighbor))

    return None


graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [],
    "E": ["H"],
    "F": [],
    "G": ["H"],
    "H": []
}

heuristic = {
    "A": 7,
    "B": 6,
    "C": 4,
    "D": 5,
    "E": 3,
    "F": 4,
    "G": 2,
    "H": 0
}

start = "A"
goal = "H"

path = greedy_best_first_search(graph, heuristic, start, goal)

if path:
    print("Path found:", " -> ".join(path))
else:
    print("No path found.")
