"""Запуск всех экспериментов и сравнение с последовательными реализациями."""
import argparse
import platform
import sys
from concurrent.futures import ThreadPoolExecutor
from statistics import median
from time import perf_counter


def parallel(n, workers, compute):
    """Каждый поток работает со своим полуинтервалом [start, stop)."""
    from threading import Barrier

    barrier = Barrier(workers)

    def run(i):
        barrier.wait()
        return compute(n * i // workers, n * (i + 1) // workers)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(run, range(workers)))


def measure(label, sequential, threaded, args):
    def timed(fn):
        samples = []
        for _ in range(args.repeat):
            start = perf_counter()
            result = fn()
            samples.append(1000 * (perf_counter() - start))
        return result, median(samples)

    reference, baseline = timed(sequential)
    row = [label, f"{baseline:.2f}"]
    for workers in args.threads:
        answer, duration = timed(lambda: threaded(workers))
        if answer != reference:
            raise AssertionError((label, workers))
        row.append(f"{duration:.2f}")
    print("| " + " | ".join(row) + " |", flush=True)


if __name__ == "__main__":
    import array_stats
    import matrix
    import primes

    parser = argparse.ArgumentParser()
    parser.add_argument("--threads", type=int, nargs="+", default=[1, 2, 4, 8])
    parser.add_argument("--repeat", type=int, default=3)
    args = parser.parse_args()
    if min(args.threads + [args.repeat]) <= 0:
        parser.error("Все параметры должны быть положительными")

    print("# Время выполнения в миллисекундах\n")
    print(f"{platform.python_implementation()} {platform.python_version()}, "
          f"{platform.system()} {platform.machine()}. "
          f"Медиана по {args.repeat} запускам. "
          "Создание потоков входит в замер, генерация входных данных исключена.\n")
    if getattr(sys, "_is_gil_enabled", lambda: True)():
        print("В этом запуске включён GIL. Потоки разделяют работу, но "
              "вычисления на Python могут замедлиться из-за переключений.\n")
    print("| Задача | Последовательно | " + " | ".join(f"{k} пот." for k in args.threads) + " |")
    print("|:---|" + "---:|" * (len(args.threads) + 1))
    for module in (array_stats, matrix, primes):
        module.experiment(args)
    print("\nВо всех строках результаты сравнивались целиком и совпали.")
