
class MinHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def peek(self):
        if not self.heap:
            return None
        return self.heap[0]

    def insert(self, value):
        self.heap.append(value)
        index = len(self.heap) - 1

        while index > 0:
            parent = (index - 1) // 2
            if self.heap[parent] <= self.heap[index]:
                break
            self.heap[parent], self.heap[index] = self.heap[index], self.heap[parent]
            index = parent

    def extract(self):
        if not self.heap:
            return None

        minimum = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            self._sift_down(0)

        return minimum

    def _sift_down(self, index):
        size = len(self.heap)

        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < size and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            index = smallest


def test_heap(values):
    heap = MinHeap()
    for value in values:
        heap.insert(value)

    print("Inserted:", values)
    print("Size:", heap.size())
    print("Peek:", heap.peek())

    result = []
    while heap.size() > 0:
        result.append(heap.extract())

    print("Extract order:", result)
    print()


if __name__ == "__main__":
    test_heap([])
    test_heap([8])
    test_heap([4, 4, 2, 2, 7])
    test_heap([5, 9, 11, 14, 19, 17, 18, 13])
