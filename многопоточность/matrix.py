from random import Random

from benchmark import measure, parallel


def multiply(a, b, workers=None):
    columns = list(zip(*b))
    result = [None] * len(a)

    def rows(start, stop):
        # В каждом потоке запись только в выделенные ему строки.
        for i in range(start, stop):
            result[i] = [sum(x * y for x, y in zip(a[i], col)) for col in columns]

    if workers is None:
        rows(0, len(a))
    else:
        parallel(len(a), workers, rows)
    return result


def experiment(args):
    rng = Random(42)
    for n in (100, 300, 500):
        a, b = [[[rng.randint(-9, 9) for _ in range(n)] for _ in range(n)]
                for _ in range(2)]
        measure(f"Матрицы, {n} × {n}", lambda: multiply(a, b),
                lambda k: multiply(a, b, k), args)
