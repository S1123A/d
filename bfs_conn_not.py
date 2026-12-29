def bfs(graph, start):
    visited = set()
    queue = [start]

    visited.add(start)

    while queue:
        vertex = queue.pop(0)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited


graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 4],
    3: [1],
    4: [2]
}

n = len(graph)

visited = bfs(graph, 0)

print("Visited Nodes:", sorted(visited))

if len(visited) == n:
    print("Graph is Connected")
else:
    print("Graph is Not Connected")