import sys

read = sys.stdin.buffer.readline
n, limit = map(int, read().split())
cats = [0] + list(map(int, read().split()))
graph = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    u, v = map(int, read().split())
    graph[u].append(v)
    graph[v].append(u)

# Храним длину непрерывной серии котов до входа в вершину.
stack = [(1, 0, 0)]
answer = 0
while stack:
    v, parent, count = stack.pop()
    count = count + 1 if cats[v] else 0
    if count > limit:
        continue
    if v != 1 and len(graph[v]) == 1:
        answer += 1
    for u in graph[v]:
        if u != parent:
            stack.append((u, v, count))
print(answer)
