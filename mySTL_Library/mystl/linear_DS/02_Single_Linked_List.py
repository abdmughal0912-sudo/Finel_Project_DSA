class Node:
    def __init__(self , data):
        self.data = data
        self.next = None

def Traversal(ptr):
    while ptr is not None:
        print(ptr.data , end=" ")
        ptr = ptr.next
    print()

# Insertion at First 
def Insertion_at_First(head , data):
    ptr = Node(data)
    ptr.next = head
    return ptr

def Insertion_at_End(head , data):
    ptr = Node(data)

    if head is None:
        return ptr
    
    p = head
    while p.next is not None:
        p = p.next
    
    p.next = ptr 
    return head


def insert_at_index(head, data, index):
    if index == 0:
        return Insertion_at_First(head, data)

    ptr = Node(data)
    p = head
    i = 0

    while i != index - 1 and p is not None:
        p = p.next
        i += 1

    if p is None:
        print("Index out of range")
        return head

    ptr.next = p.next
    p.next = ptr
    return head

def Delete_At_First(head):
    if head is None:
        return None
    return head.next

def Delete_At_End(head):
    if head is None or head.next is None:
        return None
    
    p = head
    m = head.next

    while m.next is not None:
        p = p.next
        m = m.next
    
    p.next = None
    return head

def delete_at_index(head, index):
    if head is None:
        return None

    if index == 0:
        return Delete_At_First(head)

    p = head
    m = head.next

    for _ in range(index - 1):
        if m is None:
            print("Index out of range")
            return head
        p = p.next
        m = m.next

    if m is None:
        print("Index out of range")
        return head

    p.next = m.next
    return head


# Main Programme 
head = Node(3)
first = Node(4)
second = Node(5)
third = Node(6)

head.next = first 
first.next = second
second.next = third 
third.next = None

Traversal(head)
print("\We are starting with Insertion in a Linked Lists")
head = Insertion_at_First(head , 12)
head = Insertion_at_End(head , 15)
head = insert_at_index(head , 33 , 3)
Traversal(head)
print("We are starting with Deletion in a Linked List")
head = Delete_At_First(head)
head = Delete_At_End(head)
head = delete_at_index(head , 3)
Traversal(head)