
def heapify(values, size, root):
    largest = root
    left = 2 * root + 1
    right = 2 * root + 2

    if left < size and values[left] > values[largest]:
        largest = left
    if right < size and values[right] > values[largest]:
        largest = right

    if largest != root:
        values[root], values[largest] = values[largest], values[root]
        heapify(values, size, largest)


def heap_sort(values):
    result = values.copy()
    size = len(result)

    for index in range(size // 2 - 1, -1, -1):
        heapify(result, size, index)

    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        heapify(result, end, 0)

    return result


if __name__ == "__main__":
    test_cases = [
        [4, 10, 3, 5, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [4, 2, 4, 1, 2, 4],
        []
    ]

    for numbers in test_cases:
        print("Original:", numbers)
        print("Sorted:  ", heap_sort(numbers))
        print()
