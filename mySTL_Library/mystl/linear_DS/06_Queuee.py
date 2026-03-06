class Queue:
    def __init__(self, size):
        self.size = size
        self.f = -1   # front
        self.r = -1   # rear
        self.arr = [0] * size

    def is_full(self):
        return self.r == self.size - 1

    def is_empty(self):
        return self.f == self.r

    def enqueue(self, val):
        if self.is_full():
            print("Queue is Full")
        else:
            self.r += 1
            self.arr[self.r] = val
            print(f"Enqueued Element {val}")

    def dequeue(self):
        if self.is_empty():
            print("Queue is Empty")
            return -1
        else:
            self.f += 1
            return self.arr[self.f]


q = Queue(100)

n = int(input("How many values do you want to insert? "))

for i in range(n):
    value = int(input(f"Enter Value {i+1}: "))
    q.enqueue(value)

print("Dequeuing Element", q.dequeue())
print("Dequeuing Element", q.dequeue())
print("Dequeuing Element", q.dequeue())

if q.is_empty():
    print("Queue is Empty")

if q.is_full():
    print("Queue is Full")