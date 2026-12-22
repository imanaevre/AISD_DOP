import sys

MOD1, MOD2 = 10**9 + 7, 10**9 + 9
BASE = 313


def hashes(word):
    a = b = 0
    for c in word:
        a = (a * BASE + c) % MOD1
        b = (b * BASE + c) % MOD2
    return a, b


def differs_by_one(word, known):
    a, b = hashes(word)
    p = q = 1
    for c in reversed(word):
        for other in b"abc":
            if other == c:
                continue
            # Меняем вклад одной буквы в оба полинома за O(1).
            x = (a + (other - c) * p) % MOD1
            y = (b + (other - c) * q) % MOD2
            if x * MOD2 + y in known:
                return True
        p = p * BASE % MOD1
        q = q * BASE % MOD2
    return False


read = sys.stdin.buffer.readline
n, m = map(int, read().split())
words = {}
for _ in range(n):
    word = read().strip()
    a, b = hashes(word)
    words.setdefault(len(word), set()).add(a * MOD2 + b)
for _ in range(m):
    word = read().strip()
    known = words.get(len(word))
    print("YES" if known and differs_by_one(word, known) else "NO")
