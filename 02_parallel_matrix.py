import random
import time
from concurrent.futures import ThreadPoolExecutor


def make_matrix(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(random.randint(0, 9))
        matrix.append(row)
    return matrix


def multiply_rows(a, b, c, start, end):
    n = len(a)
    for i in range(start, end):
        row = []
        for j in range(n):
            total = 0
            for k in range(n):
                total += a[i][k] * b[k][j]
            row.append(total)
        c[i] = row


def sequential(a, b):
    n = len(a)
    c = [None] * n
    multiply_rows(a, b, c, 0, n)
    return c


def parallel(a, b, workers):
    n = len(a)
    c = [None] * n
    tasks = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        for i in range(workers):
            start = i * n // workers
            end = (i + 1) * n // workers
            task = executor.submit(multiply_rows, a, b, c, start, end)
            tasks.append(task)

        for task in tasks:
            task.result()
    return c


def main():
    random.seed(42)
    for n in [100, 300, 500]:
        a = make_matrix(n)
        b = make_matrix(n)
        print("Размер", n, "x", n)

        start = time.perf_counter()
        expected = sequential(a, b)
        baseline = time.perf_counter() - start
        print("Последовательно", baseline, "с, ускорение 1.0, эталон")

        for workers in [1, 2, 4, 8]:
            start = time.perf_counter()
            result = parallel(a, b, workers)
            elapsed = time.perf_counter() - start
            print("Потоков", workers, elapsed, "с, ускорение", baseline / elapsed,
                  "совпадение", result == expected)
            assert result == expected
            del result
        del expected


if __name__ == "__main__":
    main()
