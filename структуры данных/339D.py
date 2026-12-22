import sys

read = sys.stdin.buffer.readline
levels, queries = map(int, read().split())
n = 1 << levels
tree = [0] * n + list(map(int, read().split()))
width = n
use_or = True
while width > 1:
    for v in range(width // 2, width):
        a, b = tree[2 * v], tree[2 * v + 1]
        tree[v] = a | b if use_or else a ^ b
    width //= 2
    use_or = not use_or

answers = []
for _ in range(queries):
    pos, value = map(int, read().split())
    v = n + pos - 1
    tree[v] = value
    use_or = True
    while v > 1:
        v //= 2
        a, b = tree[2 * v], tree[2 * v + 1]
        tree[v] = a | b if use_or else a ^ b
        use_or = not use_or
    answers.append(str(tree[1]))
print("\n".join(answers))
