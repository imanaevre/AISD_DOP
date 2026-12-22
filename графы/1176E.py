import sys
from collections import deque

read = sys.stdin.buffer.readline
for _ in range(int(read())):
    n, m = map(int, read().split())
    graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, read().split())
        graph[u].append(v)
        graph[v].append(u)

    # У каждой вершины есть сосед противоположной чётности в дереве BFS.
    color = [-1] * (n + 1)
    color[1] = 0
    groups = [[1], []]
    queue = deque([1])
    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if color[u] == -1:
                color[u] = 1 - color[v]
                groups[color[u]].append(u)
                queue.append(u)
    chosen = min(groups, key=len)
    print(len(chosen))
    print(*chosen)
