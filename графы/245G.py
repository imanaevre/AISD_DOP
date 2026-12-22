import sys

read = sys.stdin.buffer.readline
ids = {}
edges = []
for _ in range(int(read())):
    a, b = read().split()
    edges.append((ids.setdefault(a, len(ids)), ids.setdefault(b, len(ids))))

n = len(ids)
friends = [[] for _ in range(n)]
for u, v in edges:
    friends[u].append(v)
    friends[v].append(u)

print(n)
for name, v in ids.items():
    # Если путей длины 2 нет, подходят все, кроме самого v и его друзей.
    best = 0
    count = n - 1 - len(friends[v])
    common = [0] * n
    common[v] = -n
    for u in friends[v]:
        common[u] = -n
    for u in friends[v]:
        for candidate in friends[u]:
            common[candidate] += 1
            score = common[candidate]
            if score > best:
                best, count = score, 1
            elif score == best:
                count += 1
    print(name.decode(), count)
