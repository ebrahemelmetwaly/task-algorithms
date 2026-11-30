import sys

sys.setrecursionlimit(20000)


def merge(left_half, right_half):
    merged = []
    li = ri = 0
    while li < len(left_half) and ri < len(right_half):
        if left_half[li] <= right_half[ri]:
            merged.append(left_half[li])
            li += 1
        else:
            merged.append(right_half[ri])
            ri += 1
    merged.extend(left_half[li:])
    merged.extend(right_half[ri:])
    return merged


def merge_sort(items):
    if len(items) < 2:
        return items
    middle = len(items) // 2
    return merge(merge_sort(items[:middle]), merge_sort(items[middle:]))


def partition(items, low, high):
    pivot = items[high]
    boundary = low - 1
    for k in range(low, high):
        if items[k] <= pivot:
            boundary += 1
            items[boundary], items[k] = items[k], items[boundary]
    items[boundary + 1], items[high] = items[high], items[boundary + 1]
    return boundary + 1


def quick_sort(items, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low < high:
        split = partition(items, low, high)
        quick_sort(items, low, split - 1)
        quick_sort(items, split + 1, high)
    return items


if __name__ == "__main__":
    print(merge_sort([6, 5, 3, 1, 8, 7, 2, 4]))
    print(quick_sort([2, 8, 7, 1, 3, 5, 6, 4]))

    sample = [3, 8, 2, 5, 1, 4, 7, 6]
    split = partition(sample, 0, len(sample) - 1)
    print("partition:", sample, "q =", split + 1)
