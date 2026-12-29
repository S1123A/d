def bfs_shortest_path(graph, start, end):
    visited = set()
    queue = [[start]]

    visited.add(start)

    while queue:
        path = queue.pop(0)
        node = path[-1]

        if node == end:
            return path

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append(new_path)

    return None


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1, 6],
    4: [1, 5],
    5: [2, 4, 6],
    6: [3, 5]
}

start = 0
end = 6

path = bfs_shortest_path(graph, start, end)

if path:
    print("Shortest Path:", path)
    print("Shortest Distance:", len(path) - 1)
else:
    print("No Path Found")