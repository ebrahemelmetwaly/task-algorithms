import random
import time

from sorts import merge_sort, quick_sort


def time_sort(sort_fn, data):
    copy = list(data)
    t0 = time.perf_counter()
    sort_fn(copy)
    return round(time.perf_counter() - t0, 3)


def compare(title, sizes, make_data):
    print(f"--- {title} ---")
    for n in sizes:
        data = make_data(n)
        m = time_sort(merge_sort, data)
        q = time_sort(quick_sort, data)
        print(f"n = {n}  merge: {m} s  quick: {q} s")


if __name__ == "__main__":
    compare("random data", [1000, 10000, 100000, 1000000],
            lambda n: [random.randint(0, 1000000) for _ in range(n)])
    compare("sorted data", [1000, 2000, 4000],
            lambda n: list(range(n)))
    compare("reversed data", [1000, 2000, 4000],
            lambda n: list(range(n, 0, -1)))
