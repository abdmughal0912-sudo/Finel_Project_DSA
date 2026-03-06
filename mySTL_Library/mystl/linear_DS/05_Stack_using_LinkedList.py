class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListStack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, x):
        new_node = Node(x)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return -1

        popped_node = self.top
        self.top = self.top.next
        return popped_node.data

    def peek(self, pos):
        ptr = self.top
        for i in range(1, pos):
            if ptr is None:
                return -1
            ptr = ptr.next

        if ptr is not None:
            return ptr.data
        return -1

    def traversal(self):
        print("Stack Elements:")
        ptr = self.top
        while ptr is not None:
            print(ptr.data)
            ptr = ptr.next


# ---------------- Main Program ----------------

stack = LinkedListStack()

stack.push(12)
stack.push(17)
stack.push(22)
stack.push(13)

element = stack.pop()
print("Popped Element:", element)

stack.traversal()