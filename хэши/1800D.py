import sys

MOD1, MOD2 = 10**9 + 7, 10**9 + 9
BASE = 313


def count_strings(s):
    # При сдвиге удаляемой пары меняется ровно один символ результата.
    seen = set()
    p1 = p2 = 1
    # Идём справа налево по степеням. Начинаем с удаления последних букв.
    h1 = h2 = 0
    for c in s[:-2]:
        h1 = (h1 * BASE + c) % MOD1
        h2 = (h2 * BASE + c) % MOD2
    seen.add(h1 * MOD2 + h2)
    for i in range(len(s) - 3, -1, -1):
        delta = s[i + 2] - s[i]
        h1 = (h1 + delta * p1) % MOD1
        h2 = (h2 + delta * p2) % MOD2
        seen.add(h1 * MOD2 + h2)
        p1 = p1 * BASE % MOD1
        p2 = p2 * BASE % MOD2
    return len(seen)


read = sys.stdin.buffer.readline
for _ in range(int(read())):
    n = int(read())
    print(count_strings(read().strip()))
