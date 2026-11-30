def insertion_sort(data):
    compare_count = 0
    shift_count = 0

    for pos in range(1, len(data)):
        current = data[pos]
        prev = pos - 1

        while prev >= 0:
            compare_count += 1
            if data[prev] <= current:
                break
            data[prev + 1] = data[prev]
            shift_count += 1
            prev -= 1

        data[prev + 1] = current

    return compare_count, shift_count


def insertion_sort_trace(data):
    print("initial:", data)
    for pos in range(1, len(data)):
        current = data[pos]
        prev = pos - 1
        while prev >= 0 and data[prev] > current:
            data[prev + 1] = data[prev]
            prev -= 1
        data[prev + 1] = current
        print(f"pass {pos} (key={current}) ->", data)


def _report(label, data):
    comps, shifts = insertion_sort(data)
    print(f"{label} -> comparisons = {comps}, shifts = {shifts}")


if __name__ == "__main__":
    print("Exercise: trace insertion sort")
    insertion_sort_trace([6, 5, 3, 1, 8, 7, 2, 4])

    print("\nNumerical problem")
    _report("[4, 3, 2, 1]", [4, 3, 2, 1])
    _report("[1, 2, 3, 4]", [1, 2, 3, 4])

    factor = 3000 // 1000
    print(f"n = 3000 -> {factor}x bigger -> {factor ** 2}x the time -> 2 * {factor ** 2} = {2 * factor ** 2} ms")
