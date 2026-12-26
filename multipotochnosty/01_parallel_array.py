import random
import time
from concurrent.futures import ThreadPoolExecutor


def scan(numbers, start, end, left, right):
    total = 0
    minimum = numbers[start]
    maximum = numbers[start]
    count = 0

    for i in range(start, end):
        value = numbers[i]
        total += value
        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value
        if left <= value <= right:
            count += 1

    return total, minimum, maximum, count


def sequential(numbers, left, right):
    if not numbers:
        raise ValueError("Массив пуст")
    return scan(numbers, 0, len(numbers), left, right)


def parallel(numbers, left, right, workers):
    if not numbers:
        raise ValueError("Массив пуст")
    n = len(numbers)
    workers = min(workers, n)
    tasks = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        for i in range(workers):
            start = i * n // workers
            end = (i + 1) * n // workers
            task = executor.submit(scan, numbers, start, end, left, right)
            tasks.append(task)

        total = 0
        minimum = numbers[0]
        maximum = numbers[0]
        count = 0
        for task in tasks:
            part_sum, part_min, part_max, part_count = task.result()
            total += part_sum
            minimum = min(minimum, part_min)
            maximum = max(maximum, part_max)
            count += part_count

    return total, minimum, maximum, count


def main():
    random.seed(42)
    n = 5_000_000
    left = -100
    right = 100
    numbers = []
    for i in range(n):
        numbers.append(random.randint(-1000, 1000))

    start = time.perf_counter()
    expected = sequential(numbers, left, right)
    baseline = time.perf_counter() - start
    print("Размер", n, "Границы", left, right)
    print("Сумма, минимум, максимум, количество", expected)
    print("Последовательно", baseline, "с, ускорение 1.0, эталон")

    for workers in [1, 2, 4, 8]:
        start = time.perf_counter()
        result = parallel(numbers, left, right, workers)
        elapsed = time.perf_counter() - start
        print("Потоков", workers, elapsed, "с, ускорение", baseline / elapsed,
              "совпадение", result == expected)
        assert result == expected


if __name__ == "__main__":
    main()
