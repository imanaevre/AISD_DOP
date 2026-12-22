from math import isqrt

from benchmark import measure, parallel


def sieve(n):
    prime = bytearray([1]) * (n + 1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            prime[p * p::p] = bytes((n - p * p) // p + 1)
    return prime


def segmented(n, workers):
    if n < 2:
        return 0
    base = [p for p, ok in enumerate(sieve(isqrt(n))) if ok]

    def count(begin, end):
        left, right = begin + 2, end + 2
        flags = bytearray([1]) * (right - left)
        for p in base:
            first = max(p * p, (left + p - 1) // p * p)
            if first < right:
                flags[first - left::p] = bytes((right - 1 - first) // p + 1)
        return flags.count(1)

    return sum(parallel(n - 1, workers, count))


def experiment(args):
    for n in (1_000_000, 5_000_000, 10_000_000):
        measure(f"Простые, N = {n:,}".replace(",", " "), lambda: sieve(n).count(1),
                lambda k: segmented(n, k), args)
