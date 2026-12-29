def bfs(graph, start, destination):
    visited = set()
    queue = [[start]]

    visited.add(start)

    while queue:
        path = queue.pop(0)
        city = path[-1]

        if city == destination:
            return path

        for neighbor in graph[city]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


graph = {
    "Ahmedabad": ["Vadodara", "Rajkot"],
    "Vadodara": ["Ahmedabad", "Surat"],
    "Rajkot": ["Ahmedabad", "Jamnagar"],
    "Surat": ["Vadodara", "Mumbai"],
    "Jamnagar": ["Rajkot", "Mumbai"],
    "Mumbai": ["Surat", "Jamnagar"]
}

start = "Ahmedabad"
destination = "Mumbai"

route = bfs(graph, start, destination)

if route:
    print("Shortest Route:")
    print(" -> ".join(route))
    print("Number of Stops:", len(route) - 1)
else:
    print("No Route Found")