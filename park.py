import sys

sys.setrecursionlimit(200000)

n, m = map(int, input().split())

a = [0] + list(map(int, input().split()))

adj = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

ans = 0


def dfs(v, p, cats):
    global ans

    if a[v] == 1:
        cats += 1
    else:
        cats = 0

    if cats > m:
        return

    is_leaf = True
    for to in adj[v]:
        if to != p:
            is_leaf = False
            dfs(to, v, cats)

    if is_leaf and v != 1:
        ans += 1


dfs(1, 0, 0)

print(ans)