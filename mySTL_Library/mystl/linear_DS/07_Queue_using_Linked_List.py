class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.f = None   # Front
        self.r = None   # Rear

    def linked_list_traversal(self):
        print("Printing the elements of this linked list")
        ptr = self.f
        while ptr is not None:
            print("Element:", ptr.data)
            ptr = ptr.next

    def enqueue(self, val):
        n = Node(val)

        if self.f is None:
            # Queue is empty
            self.f = self.r = n
        else:
            self.r.next = n
            self.r = n

    def dequeue(self):
        if self.f is None:
            print("Queue is Empty")
            return -1
        else:
            ptr = self.f
            self.f = self.f.next

            # If queue becomes empty
            if self.f is None:
                self.r = None

            return ptr.data


# ---------------- Main Program ----------------

q = Queue()

q.linked_list_traversal()
print("Dequeing Element", q.dequeue())

q.enqueue(7)
q.enqueue(45)
q.enqueue(45)
q.enqueue(78)
q.enqueue(70)
q.enqueue(68)
q.enqueue(93)
q.enqueue(12)
q.enqueue(56)
q.enqueue(23)
q.enqueue(76)

print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())
print("Dequeing Element", q.dequeue())

q.linked_list_traversal()