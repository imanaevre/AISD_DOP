from collections import deque

t = int(input())

for _ in range(t):
    n, m = map(int, input().split())

    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)

    dist = [-1] * (n + 1)
    dist[1] = 0

    even_nodes = [1]
    odd_nodes = []

    q = deque([1])

    while q:
        v = q.popleft()
        for to in adj[v]:
            if dist[to] == -1:
                dist[to] = dist[v] + 1
                if dist[to] % 2 == 0:
                    even_nodes.append(to)
                else:
                    odd_nodes.append(to)
                q.append(to)

    if len(even_nodes) <= len(odd_nodes):
        ans = even_nodes
    else:
        ans = odd_nodes

    print(len(ans))
    print(*ans)