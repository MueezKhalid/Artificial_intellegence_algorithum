from heapq import heappush, heappop


def uniform_cost_search(graph, start, goal):
    frontier = [(0, start)]
    parent = {start: None}
    best_cost = {start: 0}

    while frontier:
        cost, current = heappop(frontier)

        if cost != best_cost[current]:
            continue

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1], cost

        for neighbor, edge_cost in graph.get(current, []):
            new_cost = cost + edge_cost

            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                parent[neighbor] = current
                heappush(frontier, (new_cost, neighbor))

    return None, float("inf")


graph = {
    "A": [("B", 2), ("C", 5)],
    "B": [("D", 4), ("E", 2)],
    "C": [("F", 3)],
    "D": [("G", 3)],
    "E": [("G", 1)],
    "F": [("G", 2)],
    "G": []
}

start = "A"
goal = "G"

path, total_cost = uniform_cost_search(graph, start, goal)

if path:
    print("Path found:", " -> ".join(path))
    print("Total cost:", total_cost)
else:
    print("No path found.")
