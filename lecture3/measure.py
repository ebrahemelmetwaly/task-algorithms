import math
import random
import time

import heap_sort
from sorts import merge_sort, quick_sort


def time_sort(sort_fn, data):
    copy = list(data)
    t0 = time.perf_counter()
    sort_fn(copy)
    return round(time.perf_counter() - t0, 3)


def main():
    for n in [1000, 10000, 100000, 1000000]:
        data = [random.randint(0, 1000000) for _ in range(n)]

        heap_sort.comparison_count = 0
        heap_time = time_sort(heap_sort.heap_sort, data)
        heap_comps = heap_sort.comparison_count

        merge_time = time_sort(merge_sort, data)
        quick_time = time_sort(quick_sort, data)

        print(f"n = {n}")
        print(f"  heap: {heap_time} s  merge: {merge_time} s  quick: {quick_time} s")
        print(f"  heap sort comparisons: {heap_comps}  n log2 n: {round(n * math.log2(n))}")


if __name__ == "__main__":
    main()
