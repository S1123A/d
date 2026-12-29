def bfs(graph, start, n):
    visited = [False] * n
    queue = []

    visited[start] = True
    queue.append(start)

    print("BFS Traversal:", end=" ")

    while queue:
        vertex = queue.pop(0)
        print(vertex, end=" ")

        for i in range(n):
            if graph[vertex][i] == 1 and not visited[i]:
                visited[i] = True
                queue.append(i)


graph = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 1],
    [1, 0, 0, 0, 0],
    [0, 1, 0, 0, 0],
    [0, 1, 0, 0, 0]
]

n = len(graph)
start = 0

bfs(graph, start, n)