import math
import time
from concurrent.futures import ThreadPoolExecutor


def sieve(limit):
    flags = [True] * (limit + 1)
    flags[0] = False
    if limit >= 1:
        flags[1] = False

    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            for multiple in range(p * p, limit + 1, p):
                flags[multiple] = False
    return flags


def sequential(n):
    flags = sieve(n)
    return flags.count(True)


def count_segment(start, end, primes):
    flags = [True] * (end - start)
    for p in primes:
        first = (start + p - 1) // p * p
        first = max(first, p * p)
        for multiple in range(first, end, p):
            flags[multiple - start] = False
    return flags.count(True)


def parallel(n, workers):
    if n < 2:
        return 0
    limit = math.isqrt(n)
    flags = sieve(limit)
    primes = []
    for p in range(2, limit + 1):
        if flags[p]:
            primes.append(p)

    length = n - 1
    tasks = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        for i in range(workers):
            start = 2 + i * length // workers
            end = 2 + (i + 1) * length // workers
            task = executor.submit(count_segment, start, end, primes)
            tasks.append(task)

        total = 0
        for task in tasks:
            total += task.result()
    return total


def main():
    answers = {1_000_000: 78_498, 5_000_000: 348_513, 10_000_000: 664_579}
    for n in answers:
        start = time.perf_counter()
        expected = sequential(n)
        baseline = time.perf_counter() - start
        print("Размер", n, "Простых", expected)
        print("Последовательно", baseline, "с, ускорение 1.0, проверка",
              expected == answers[n])
        assert expected == answers[n]

        for workers in [1, 2, 4, 8]:
            start = time.perf_counter()
            result = parallel(n, workers)
            elapsed = time.perf_counter() - start
            print("Потоков", workers, elapsed, "с, ускорение", baseline / elapsed,
                  "совпадение", result == expected)
            assert result == expected


if __name__ == "__main__":
    main()
