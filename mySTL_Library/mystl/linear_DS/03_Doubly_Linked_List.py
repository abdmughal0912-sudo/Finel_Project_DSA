class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


# Traversal Forward
def traversal_forward(ptr):
    while ptr is not None:
        print(ptr.data, end=" ")
        ptr = ptr.next
    print()


# Traversal Backward
def traversal_backward(ptr):
    while ptr is not None:
        print(ptr.data, end=" ")
        ptr = ptr.prev
    print()


# Insert At First
def insert_at_first(head, data):
    ptr = Node(data)
    ptr.next = head

    if head is not None:
        head.prev = ptr

    return ptr


# Insert At End
def insert_at_end(head, data):
    ptr = Node(data)

    if head is None:
        return ptr

    p = head
    while p.next is not None:
        p = p.next

    p.next = ptr
    ptr.prev = p

    return head


# Insert At Index
def insert_at_index(head, data, index):
    if index == 0:
        return insert_at_first(head, data)

    ptr = Node(data)
    p = head
    i = 0

    while p is not None and i < index - 1:
        p = p.next
        i += 1

    if p is None:
        print("Index out of bounds")
        return head

    ptr.next = p.next
    ptr.prev = p

    if p.next is not None:
        p.next.prev = ptr

    p.next = ptr

    return head


# Delete At First
def delete_at_first(head):
    if head is None:
        return None

    head = head.next

    if head is not None:
        head.prev = None

    return head


# Delete At End
def delete_at_end(head):
    if head is None:
        return None

    if head.next is None:
        return None

    p = head
    while p.next is not None:
        p = p.next

    p.prev.next = None

    return head


# Delete At Index
def delete_at_index(head, index):
    if head is None:
        return None

    if index == 0:
        return delete_at_first(head)

    p = head
    i = 0

    while p is not None and i < index:
        p = p.next
        i += 1

    if p is None:
        print("Index out of bounds")
        return head

    if p.prev is not None:
        p.prev.next = p.next

    if p.next is not None:
        p.next.prev = p.prev

    return head


# Creating initial linked list
head = Node(11)
second = Node(7)
third = Node(17)
fourth = Node(23)

head.next = second
second.prev = head

second.next = third
third.prev = second

third.next = fourth
fourth.prev = third

print("Initial list:")
traversal_forward(head)

# Insert operations
head = insert_at_first(head, 21)
head = insert_at_end(head, 67)
head = insert_at_index(head, 44, 3)

print("After insertions:")
traversal_forward(head)

# Traverse backward
print("Traversing backward from end:")
last = head
while last.next is not None:
    last = last.next
traversal_backward(last)

# Delete operations
head = delete_at_first(head)
head = delete_at_end(head)
head = delete_at_index(head, 3)

print("\nAfter deletions:")
print("Forward traversal:")
traversal_forward(head)