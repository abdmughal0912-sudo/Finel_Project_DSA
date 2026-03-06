# ===================================
# Doubly Linked List Node
# ===================================

class DoublyNode:
    def __init__(self, key=None, value=None):
        self.key = key        # Key (can be used in LRU cache)
        self.value = value    # Value (data)
        self.prev = None      # Pointer to previous node
        self.next = None      # Pointer to next node

    def __repr__(self):
        return f"DoublyNode({self.key}, {self.value})"


# ===================================
# Doubly Linked List Class
# ===================================

class DoublyLinkedList:
    def __init__(self):
        # Dummy head and tail for easier insertion/removal
        self.head = DoublyNode()
        self.tail = DoublyNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    # Add node right after head (for MRU in cache)
    def add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head

        self.head.next.prev = node
        self.head.next = node

    # Remove a node
    def remove_node(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    # Remove last node (LRU in cache)
    def remove_last(self):
        if self.head.next == self.tail:
            return None  # List empty

        last = self.tail.prev
        self.remove_node(last)
        return last

    # Display list
    def display(self):
        current = self.head.next
        nodes = []
        while current != self.tail:
            nodes.append(f"({current.key}:{current.value})")
            current = current.next
        print(" <-> ".join(nodes))


# ===================================
# Main Test
# ===================================
if __name__ == "__main__":

    print("=== Doubly Linked List Demo ===")

    dll = DoublyLinkedList()

    # Create nodes
    node1 = DoublyNode(1, "A")
    node2 = DoublyNode(2, "B")
    node3 = DoublyNode(3, "C")

    # Add nodes to front
    dll.add_to_front(node1)
    dll.add_to_front(node2)
    dll.add_to_front(node3)

    dll.display()  # Expected: (3:C) <-> (2:B) <-> (1:A)

    # Remove a node
    dll.remove_node(node2)
    dll.display()  # Expected: (3:C) <-> (1:A)

    # Remove last node
    last = dll.remove_last()
    print("Removed last:", last)
    dll.display()  # Expected: (3:C)