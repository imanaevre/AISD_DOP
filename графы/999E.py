import sys


def components(graph, reverse):
    """Алгоритм Косарайю без рекурсии. Метка ~v означает выход из v."""
    seen = bytearray(len(graph))
    order = []
    for start in range(len(graph)):
        if seen[start]:
            continue
        stack = [start]
        while stack:
            v = stack.pop()
            if v < 0:
                order.append(~v)
            elif not seen[v]:
                seen[v] = 1
                stack.append(~v)
                stack.extend(graph[v])

    label = [-1] * len(graph)
    count = 0
    for start in reversed(order):
        if label[start] != -1:
            continue
        label[start] = count
        stack = [start]
        while stack:
            v = stack.pop()
            for u in reverse[v]:
                if label[u] == -1:
                    label[u] = count
                    stack.append(u)
        count += 1
    return label, count


read = sys.stdin.buffer.readline
n, m, s = map(int, read().split())
graph = [[] for _ in range(n)]
reverse = [[] for _ in range(n)]
for _ in range(m):
    a, b = map(int, read().split())
    graph[a - 1].append(b - 1)
    reverse[b - 1].append(a - 1)

label, count = components(graph, reverse)
# Достаточно соединить столицу с каждым другим истоком конденсации.
needs_edge = [True] * count
needs_edge[label[s - 1]] = False
for v in range(n):
    for u in graph[v]:
        if label[v] != label[u]:
            needs_edge[label[u]] = False
print(sum(needs_edge))
