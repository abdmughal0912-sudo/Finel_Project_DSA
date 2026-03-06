# ===============================
# Heap Implementation (Min Heap)
# ===============================

class MinHeap:
    def __init__(self):
        self.heap = []

    # Get parent index
    def parent(self, i):
        return (i - 1) // 2

    # Get left child index
    def left(self, i):
        return 2 * i + 1

    # Get right child index
    def right(self, i):
        return 2 * i + 2

    # Insert element
    def insert(self, value):
        self.heap.append(value)
        self._heapify_up(len(self.heap) - 1)

    # Heapify upward
    def _heapify_up(self, index):
        while index > 0 and self.heap[self.parent(index)] > self.heap[index]:
            self.heap[self.parent(index)], self.heap[index] = \
                self.heap[index], self.heap[self.parent(index)]
            index = self.parent(index)

    # Remove minimum element
    def extract_min(self):
        if len(self.heap) == 0:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)

        return root

    # Heapify downward
    def _heapify_down(self, index):
        smallest = index
        left = self.left(index)
        right = self.right(index)

        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left

        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = \
                self.heap[smallest], self.heap[index]
            self._heapify_down(smallest)

    # Get minimum without removing
    def get_min(self):
        if len(self.heap) > 0:
            return self.heap[0]
        return None

    # Display heap
    def display(self):
        print("Heap:", self.heap)


# ===============================
# Main Program
# ===============================
if __name__ == "__main__":
    print("=== Min Heap Demo ===")

    h = MinHeap()

    h.insert(10)
    h.insert(4)
    h.insert(15)
    h.insert(2)
    h.insert(7)

    h.display()

    print("Minimum:", h.get_min())
    print("Extracted Min:", h.extract_min())

    h.display()