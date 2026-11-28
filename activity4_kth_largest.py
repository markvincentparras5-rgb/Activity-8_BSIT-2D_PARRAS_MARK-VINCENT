
import heapq


def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        return None

    min_heap = []

    for number in numbers:
        heapq.heappush(min_heap, number)

        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return min_heap[0]


if __name__ == "__main__":
    test_cases = [
        ([7, 2, 9, 4, 15, 6], 3),
        ([8], 1),
        ([5, 5, 2, 5, 1], 2),
        ([12, 3, 19, 7, 4, 15, 8], 4),
        ([], 1)
    ]

    for numbers, k in test_cases:
        answer = kth_largest(numbers, k)

        if answer is not None:
            sorted_answer = sorted(numbers, reverse=True)[k - 1]
            print("Numbers:", numbers)
            print("K:", k)
            print("Kth largest:", answer)
            print("Check using sorting:", sorted_answer)
            print("Correct:", answer == sorted_answer)
        else:
            print("Numbers:", numbers, "| K:", k, "| Invalid input")
        print()
