"""Перестановки как точки (позиция в A, позиция в B). Рекомендуется PyPy 3."""
import sys

BLOCK = 64


def solve():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    pos = [0] * (n + 1)
    for i, value in enumerate(map(int, read().split())):
        pos[value] = i
    x_at_y = [pos[v] for v in map(int, read().split())]
    y_at_x = [0] * n

    # Двумерное дерево Фенвика хранит суммы по целым квадратным блокам.
    size = (n + BLOCK - 1) // BLOCK
    tree = [[0] * (size + 1) for _ in range(size + 1)]

    def add(x, y, delta):
        i = x // BLOCK + 1
        while i <= size:
            row = tree[i]
            j = y // BLOCK + 1
            while j <= size:
                row[j] += delta
                j += j & -j
            i += i & -i

    def prefix(i, j):
        result = 0
        while i:
            row = tree[i]
            k = j
            while k:
                result += row[k]
                k &= k - 1
            i &= i - 1
        return result

    for y, x in enumerate(x_at_y):
        y_at_x[x] = y
        add(x, y, 1)

    answers = []
    for _ in range(m):
        query = list(map(int, read().split()))
        if query[0] == 2:
            a, b = query[1] - 1, query[2] - 1
            x, u = x_at_y[a], x_at_y[b]
            if x // BLOCK != u // BLOCK and a // BLOCK != b // BLOCK:
                add(x, a, -1)
                add(u, b, -1)
                add(x, b, 1)
                add(u, a, 1)
            x_at_y[a], x_at_y[b] = u, x
            y_at_x[x], y_at_x[u] = b, a
            continue

        _, left, right, low, high = query
        left -= 1
        low -= 1
        # Сначала считаем боковые полосы. Затем срезаем верх и низ
        # только между полосами, чтобы не учесть углы дважды.
        count = 0
        while left < right and left % BLOCK:
            count += low <= y_at_x[left] < high
            left += 1
        while left < right and right % BLOCK:
            right -= 1
            count += low <= y_at_x[right] < high
        while low < high and low % BLOCK:
            count += left <= x_at_y[low] < right
            low += 1
        while low < high and high % BLOCK:
            high -= 1
            count += left <= x_at_y[high] < right
        if left < right and low < high:
            a, b = left // BLOCK, right // BLOCK
            c, d = low // BLOCK, high // BLOCK
            count += prefix(b, d) - prefix(a, d) - prefix(b, c) + prefix(a, c)
        answers.append(str(count))
    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    solve()
