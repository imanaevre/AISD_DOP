from string import ascii_lowercase


def alphabet(words):
    edges = {c: set() for c in ascii_lowercase}
    degree = dict.fromkeys(ascii_lowercase, 0)
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                if y not in edges[x]:
                    edges[x].add(y)
                    degree[y] += 1
                break
        else:
            if len(a) > len(b):
                return "Impossible"

    order = [c for c in ascii_lowercase if degree[c] == 0]
    for x in order:
        for y in sorted(edges[x]):
            degree[y] -= 1
            if degree[y] == 0:
                order.append(y)
    return "".join(order) if len(order) == 26 else "Impossible"


print(alphabet([input() for _ in range(int(input()))]))
