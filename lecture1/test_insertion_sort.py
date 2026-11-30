import random

from insertion_sort import insertion_sort


def assert_sorts_correctly(data):
    expected = sorted(data)
    insertion_sort(data)
    assert data == expected, data


fixed_cases = [
    [],
    [5],
    [2, 1],
    [3, 3, 3, 3],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
]
for case in fixed_cases:
    assert_sorts_correctly(case)

for _ in range(100):
    size = random.randint(0, 50)
    assert_sorts_correctly([random.randint(-50, 50) for _ in range(size)])

# exact (comparisons, shifts) counts
assert insertion_sort([7, 3, 9, 2, 5]) == (8, 6)
assert insertion_sort([4, 3, 2, 1]) == (6, 6)
assert insertion_sort([1, 2, 3, 4]) == (3, 0)

print("all tests passed")
