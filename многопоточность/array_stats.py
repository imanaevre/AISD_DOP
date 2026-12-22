from array import array
from random import Random

from benchmark import measure, parallel


def stats(values, start, stop, left, right):
    total = inside = 0
    low = high = values[start]
    for i in range(start, stop):
        value = values[i]
        total += value
        if value < low:
            low = value
        if value > high:
            high = value
        inside += left <= value <= right
    return total, low, high, inside


def threaded_stats(values, left, right, workers):
    parts = parallel(len(values), min(workers, len(values)),
                     lambda a, b: stats(values, a, b, left, right))
    totals, lows, highs, counts = zip(*parts)
    return sum(totals), min(lows), max(highs), sum(counts)


def experiment(args):
    rng = Random(17)
    n = 5_000_000
    values = array("i", (rng.randint(-1000, 1000) for _ in range(n)))
    measure("Массив, 5 000 000", lambda: stats(values, 0, n, -100, 100),
            lambda k: threaded_stats(values, -100, 100, k), args)
