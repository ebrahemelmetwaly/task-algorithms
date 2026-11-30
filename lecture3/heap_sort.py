comparison_count = 0


def sift_down(heap, size, root):
    global comparison_count
    while True:
        biggest = root
        left_child = 2 * root + 1
        right_child = left_child + 1

        for child in (left_child, right_child):
            if child < size:
                comparison_count += 1
                if heap[child] > heap[biggest]:
                    biggest = child

        if biggest == root:
            return
        heap[root], heap[biggest] = heap[biggest], heap[root]
        root = biggest


heapify = sift_down


def build_max_heap(items):
    size = len(items)
    for idx in reversed(range(size // 2)):
        sift_down(items, size, idx)
    return items


def heap_sort(items):
    build_max_heap(items)
    for last in range(len(items) - 1, 0, -1):
        items[0], items[last] = items[last], items[0]
        sift_down(items, last, 0)
    return items


def heap_insert(heap, value):
    heap.append(value)
    child = len(heap) - 1
    while child > 0:
        parent = (child - 1) // 2
        if heap[parent] >= heap[child]:
            break
        heap[parent], heap[child] = heap[child], heap[parent]
        child = parent
    return heap


if __name__ == "__main__":
    print("build max heap:", build_max_heap([3, 9, 2, 1, 4, 5]))

    demo = [16, 14, 10, 8, 7, 9, 3, 2, 4, 1]
    for step in (1, 2):
        last = len(demo) - step
        demo[0], demo[last] = demo[last], demo[0]
        sift_down(demo, last, 0)
        print(f"after iteration {step}:", demo)

    print("insert 15:", heap_insert([16, 14, 10, 8, 7, 9, 3], 15))
