
import heapq


def merge_k_sorted_arrays(arrays):
    min_heap = []

    
    for array_index, array in enumerate(arrays):
        if array:
            heapq.heappush(min_heap, (array[0], array_index, 0))

    merged = []

    while min_heap:
        value, array_index, element_index = heapq.heappop(min_heap)
        merged.append(value)

        next_index = element_index + 1
        if next_index < len(arrays[array_index]):
            next_value = arrays[array_index][next_index]
            heapq.heappush(
                min_heap,
                (next_value, array_index, next_index)
            )

    return merged


if __name__ == "__main__":
    test_cases = [
        [[1, 5, 9], [2, 6], [0, 12]],
        [[], [3], []],
        [[1, 1, 3], [1, 2, 2], [3, 3]],
        [[1, 4, 8, 10], [2, 5], [3, 6, 7, 9]]
    ]

    for arrays in test_cases:
        result = merge_k_sorted_arrays(arrays)
        print("Input arrays:", arrays)
        print("Merged:", result)
        print("Fully sorted:", result == sorted(result))
        print()
