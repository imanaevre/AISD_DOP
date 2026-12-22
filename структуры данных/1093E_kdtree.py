"""1093E. Альтернативное решение с KD-деревом по всем возможным точкам."""
import sys


class Node:
    __slots__ = ("xmin", "xmax", "ymin", "ymax", "parent", "children", "points", "count")

    def __init__(self, points, leaves, axis=0, parent=None):
        self.parent = parent
        self.count = 0
        self.xmin = min(x for x, _ in points)
        self.xmax = max(x for x, _ in points)
        self.ymin = min(y for _, y in points)
        self.ymax = max(y for _, y in points)
        if len(points) <= 16:
            self.points = points
            self.children = ()
            for point in points:
                leaves[point] = self
        else:
            points.sort(key=lambda p: p[axis])
            mid = len(points) // 2
            self.points = ()
            self.children = (Node(points[:mid], leaves, 1 - axis, self),
                             Node(points[mid:], leaves, 1 - axis, self))

    def query(self, x1, x2, y1, y2, active):
        total = 0
        stack = [self]
        while stack:
            node = stack.pop()
            if (not node.count or x2 < node.xmin or x1 > node.xmax
                    or y2 < node.ymin or y1 > node.ymax):
                continue
            if (x1 <= node.xmin and node.xmax <= x2
                    and y1 <= node.ymin and node.ymax <= y2):
                total += node.count
            elif node.children:
                stack.extend(node.children)
            else:
                for x, y in node.points:
                    if x1 <= x <= x2 and y1 <= y <= y2 and active[y] == x:
                        total += 1
        return total


def solve():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    pos = [0] * (n + 1)
    for i, value in enumerate(map(int, read().split()), 1):
        pos[value] = i
    active = [0] + [pos[v] for v in map(int, read().split())]
    queries = [tuple(map(int, read().split())) for _ in range(m)]

    # Пробный проход на копии определяет координаты всех будущих точек.
    future = active.copy()
    points = {(future[y], y) for y in range(1, n + 1)}
    for q in queries:
        if q[0] == 2:
            _, a, b = q
            future[a], future[b] = future[b], future[a]
            points.add((future[a], a))
            points.add((future[b], b))
    leaves = {}
    tree = Node(list(points), leaves)
    del points, future

    def update(y, delta):
        node = leaves[active[y], y]
        while node is not None:
            node.count += delta
            node = node.parent

    for y in range(1, n + 1):
        update(y, 1)
    answers = []
    for q in queries:
        if q[0] == 1:
            _, left, right, low, high = q
            answers.append(str(tree.query(left, right, low, high, active)))
        else:
            _, a, b = q
            update(a, -1)
            update(b, -1)
            active[a], active[b] = active[b], active[a]
            update(a, 1)
            update(b, 1)
    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    solve()
