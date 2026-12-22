import sys

read = sys.stdin.buffer.readline
n = int(read())
points = [tuple(map(int, read().split())) for _ in range(n)]
cost = list(map(int, read().split()))
k = list(map(int, read().split()))

# Виртуальная вершина уже в MST. Ребро из неё означает постройку станции.
parent = [-1] * n
remaining = list(range(n))
total = 0
stations = []
wires = []
while remaining:
    v = min(remaining, key=cost.__getitem__)
    remaining.remove(v)
    total += cost[v]
    if parent[v] == -1:
        stations.append(v + 1)
    else:
        wires.append((v + 1, parent[v] + 1))
    x, y = points[v]
    for u in remaining:
        a, b = points[u]
        price = (abs(x - a) + abs(y - b)) * (k[v] + k[u])
        if price < cost[u]:
            cost[u] = price
            parent[u] = v

print(total)
print(len(stations))
print(*stations)
print(len(wires))
for u, v in wires:
    print(u, v)
