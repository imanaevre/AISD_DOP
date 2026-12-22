"""Random Walk. Запускать в CPython с модулем _decimal."""
import sys
from decimal import Decimal, getcontext

MOD = 998244353
WIDTH = 24  # Любой коэффициент свёртки меньше 100001 * MOD**2 < 10**24.
getcontext().prec = 6_000_000
getcontext().Emax = 6_000_000


def pack(values):
    return Decimal("".join(str(v).zfill(WIDTH) for v in reversed(values)))


def product_slice(a, b, left, right):
    # Целочисленное умножение в libmpdec вычисляет свёртку без округления.
    digits = str(a * b).zfill(right * WIDTH)
    end = len(digits) - left * WIDTH
    return [int(digits[i - WIDTH:i]) % MOD
            for i in range(end, end - (right - left) * WIDTH, -WIDTH)]


def reciprocal(series):
    # Ньютон: B <- B(2 - AB). Младшие m коэффициентов B уже верны.
    result = [1]
    while len(result) < len(series):
        m = len(result)
        size = min(2 * m, len(series))
        b = pack(result)
        error = product_slice(pack(series[:size]), b, m, size)
        correction = product_slice(b, pack(error), 0, size - m)
        result.extend((-x) % MOD for x in correction)
    return result


def solve():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    t = next(data)
    queries = [next(data) for _ in range(t)]
    limit = max(queries)

    # P(возврат через 2k шагов) = (C(2k,k) / 4**k)**2.
    returns = [1]
    for k in range(1, limit // 2 + 1):
        ratio = (2 * k - 1) * pow(2 * k, -1, MOD) % MOD
        returns.append(returns[-1] * ratio * ratio % MOD)

    # Разбиение по последнему визиту в начало даёт R(z)Q(z) = 1/(1-z).
    # Обращая путь, получаем Q[n] = P(на шаге n посещена новая точка).
    inv = reciprocal(returns)
    answers = []
    survival = total = 0
    for step in range(limit + 1):
        if step % 2 == 0:
            survival = (survival + inv[step // 2]) % MOD
        total = (total + survival) % MOD
        answers.append(total)
    print("\n".join(str(answers[n]) for n in queries))


if __name__ == "__main__":
    solve()
