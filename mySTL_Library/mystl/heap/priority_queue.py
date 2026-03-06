# ==================================
# Priority Queue using Min Heap
# ==================================

class PriorityQueue:
    def __init__(self):
        self.heap = []

    # Parent index
    def parent(self, i):
        return (i - 1) // 2

    # Left child index
    def left(self, i):
        return 2 * i + 1

    # Right child index
    def right(self, i):
        return 2 * i + 2

    # Check if empty
    def is_empty(self):
        return len(self.heap) == 0

    # Insert element with priority
    def enqueue(self, value, priority):
        node = (priority, value)
        self.heap.append(node)
        self._heapify_up(len(self.heap) - 1)

    # Heapify upward
    def _heapify_up(self, index):
        while index > 0 and self.heap[self.parent(index)][0] > self.heap[index][0]:
            self.heap[self.parent(index)], self.heap[index] = \
                self.heap[index], self.heap[self.parent(index)]
            index = self.parent(index)

    # Remove highest priority element (smallest priority number)
    def dequeue(self):
        if self.is_empty():
            return None

        if len(self.heap) == 1:
            return self.heap.pop()[1]

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)

        return root[1]

    # Heapify downward
    def _heapify_down(self, index):
        smallest = index
        left = self.left(index)
        right = self.right(index)

        if left < len(self.heap) and self.heap[left][0] < self.heap[smallest][0]:
            smallest = left

        if right < len(self.heap) and self.heap[right][0] < self.heap[smallest][0]:
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = \
                self.heap[smallest], self.heap[index]
            self._heapify_down(smallest)

    # Peek highest priority element
    def peek(self):
        if not self.is_empty():
            return self.heap[0][1]
        return None

    # Display queue
    def display(self):
        print("Priority Queue:", self.heap)


# ==================================
# Main Program
# ==================================
if __name__ == "__main__":
    print("=== Priority Queue Demo ===")

    pq = PriorityQueue()

    pq.enqueue("Task A", 3)
    pq.enqueue("Task B", 1)
    pq.enqueue("Task C", 2)
    pq.enqueue("Task D", 0)

    pq.display()

    print("Peek:", pq.peek())
    print("Dequeue:", pq.dequeue())

    pq.display()