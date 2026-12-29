def dfs(graph, node, visited):
    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


def is_connected(graph):
    visited = set()

    start = next(iter(graph))
    dfs(graph, start, visited)

    return len(visited) == len(graph)


graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 4],
    3: [1],
    4: [2]
}

if is_connected(graph):
    print("Graph is Connected")
else:
    print("Graph is Not Connected")