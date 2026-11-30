import random

from sorts import merge_sort, quick_sort

cases = [
    [],
    [1],
    [2, 1],
    [5, 5, 5, 5],
    [3, 1, 2, 3, 1],
    [1, 2, 3, 4, 5, 6],
    [6, 5, 4, 3, 2, 1],
]
cases += [
    [random.randint(-100, 100) for _ in range(random.randint(0, 100))]
    for _ in range(100)
]

for case in cases:
    expected = sorted(case)
    assert merge_sort(list(case)) == expected, case
    assert quick_sort(list(case)) == expected, case

print("all tests passed")
