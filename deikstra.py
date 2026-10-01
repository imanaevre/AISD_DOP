import heapq

n, m = map(int, input().split())

adj = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v, w = map(int, input().split())
    adj[u].append((v, w))
    adj[v].append((u, w))

dist = [float('inf')] * (n + 1)
dist[1] = 0

p = [0] * (n + 1)

pq = [(0, 1)]

while pq:
    d, v = heapq.heappop(pq)

    if d > dist[v]:
        continue

    for to, weight in adj[v]:
        if dist[v] + weight < dist[to]:
            dist[to] = dist[v] + weight
            p[to] = v
            heapq.heappush(pq, (dist[to], to))

if dist[n] == float('inf'):
    print(-1)
else:
    path = []
    curr = n
    while curr != 0:
        path.append(curr)
        curr = p[curr]

    path.reverse()
    print(*path)