class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.f = 0
        self.r = 0
        self.arr = [0] * size

    def is_full(self):
        return (self.r + 1) % self.size == self.f

    def is_empty(self):
        return self.r == self.f

    def enqueue(self, val):
        if self.is_full():
            print("Queue Overflow")
        else:
            self.r = (self.r + 1) % self.size
            self.arr[self.r] = val
            print(f"Enqueued {val}")

    def dequeue(self):
        if self.is_empty():
            print("Queue is Empty")
            return -1
        else:
            self.f = (self.f + 1) % self.size
            return self.arr[self.f]


# ---------------- Main Program ----------------

q = CircularQueue(5)

q.enqueue(12)
q.enqueue(15)
q.enqueue(20)
q.enqueue(20)

print("Dequeuing Element", q.dequeue())
print("Dequeuing Element", q.dequeue())
print("Dequeuing Element", q.dequeue())
print("Dequeuing Element", q.dequeue())

q.enqueue(22)

if q.is_empty():
    print("Queue is Empty")

if q.is_full():
    print("Queue is Full")