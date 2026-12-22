import sys

read = sys.stdin.buffer.readline
for _ in range(int(read())):
    n = int(read())
    seen = {}
    pairs = 0
    for i, number in enumerate(map(int, read().split())):
        # a[j] - a[i] = j - i тогда и только тогда, когда a[j] - j = a[i] - i.
        key = number - i
        previous = seen.get(key, 0)
        pairs += previous
        seen[key] = previous + 1
    print(pairs)
