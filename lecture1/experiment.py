import random
import time

from insertion_sort import insertion_sort

SIZES = [100, 500, 1000, 2000, 3000, 4000, 5000]


def build_inputs(n):
    return {
        "sorted": list(range(n)),
        "reversed": list(range(n, 0, -1)),
        "random": [random.randint(0, 10000) for _ in range(n)],
    }


def run_case(original):
    data = list(original)
    t0 = time.perf_counter()
    comps, shifts = insertion_sort(data)
    elapsed_ms = (time.perf_counter() - t0) * 1000
    assert data == sorted(original)
    return comps, shifts, elapsed_ms


def main():
    print(f"{'n':<6}{'input':<10}{'comparisons':<14}{'shifts':<12}time (ms)")
    for n in SIZES:
        for kind, original in build_inputs(n).items():
            comps, shifts, ms = run_case(original)
            print(f"{n:<6}{kind:<10}{comps:<14}{shifts:<12}{ms:.2f}")
        print()


if __name__ == "__main__":
    main()
