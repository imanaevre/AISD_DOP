import sys
from heapq import heappop, heappush

read = sys.stdin.buffer.readline
n, m = map(int, read().split())
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v, weight = map(int, read().split())
    graph[u].append((v, weight))
    graph[v].append((u, weight))

dist = [float("inf")] * (n + 1)
parent = [0] * (n + 1)
dist[1] = 0
heap = [(0, 1)]
while heap:
    d, v = heappop(heap)
    if d != dist[v]:
        continue
    if v == n:
        break
    for u, weight in graph[v]:
        if d + weight < dist[u]:
            dist[u] = d + weight
            parent[u] = v
            heappush(heap, (dist[u], u))

if dist[n] == float("inf"):
    print(-1)
else:
    path = []
    while n:
        path.append(n)
        n = parent[n]
    print(*reversed(path))
