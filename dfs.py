def dfs(graph, start, visited):
    visited[start] = True
    print(start, end=" ")

    for i in range(len(graph)):
        if graph[start][i] == 1 and not visited[i]:
            dfs(graph, i, visited)


graph = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 1],
    [1, 0, 0, 0, 0],
    [0, 1, 0, 0, 0],
    [0, 1, 0, 0, 0]
]

n = len(graph)
visited = [False] * n

print("DFS Traversal:", end=" ")
dfs(graph, 0, visited)