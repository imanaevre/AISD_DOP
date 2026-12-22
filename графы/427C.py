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
n = int(read())
costs = list(map(int, read().split()))
m = int(read())
graph = [[] for _ in range(n)]
reverse = [[] for _ in range(n)]
for _ in range(m):
    a, b = map(int, read().split())
    graph[a - 1].append(b - 1)
    reverse[b - 1].append(a - 1)

label, count = components(graph, reverse)
minimum = [10**18] * count
ways = [0] * count
for c, price in zip(label, costs):
    if price < minimum[c]:
        minimum[c], ways[c] = price, 1
    elif price == minimum[c]:
        ways[c] += 1

answer = 1
for choices in ways:
    answer = answer * choices % 1_000_000_007
print(sum(minimum), answer)
