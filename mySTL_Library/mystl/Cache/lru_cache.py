# ==========================================
# LRU Cache Implementation (Full Version)
# ==========================================


# --------------------------
# Doubly Linked List Node
# --------------------------
class DoublyNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


# --------------------------
# LRU Cache Class
# --------------------------
class LRUCache:

    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # Dictionary for O(1) access

        # Create dummy head and tail
        self.head = DoublyNode(0, 0)
        self.tail = DoublyNode(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    # --------------------------
    # Remove node from list
    # --------------------------
    def _remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    # --------------------------
    # Add node right after head
    # (Most Recently Used)
    # --------------------------
    def _add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head

        self.head.next.prev = node
        self.head.next = node

    # --------------------------
    # Get value
    # --------------------------
    def get(self, key):

        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Move accessed node to front
        self._remove(node)
        self._add_to_front(node)

        return node.value

    # --------------------------
    # Put key-value
    # --------------------------
    def put(self, key, value):

        if key in self.cache:
            node = self.cache[key]
            node.value = value

            # Move to front
            self._remove(node)
            self._add_to_front(node)

        else:
            # If capacity full → remove LRU
            if len(self.cache) >= self.capacity:
                lru = self.tail.prev
                self._remove(lru)
                del self.cache[lru.key]

            new_node = DoublyNode(key, value)
            self.cache[key] = new_node
            self._add_to_front(new_node)

    # --------------------------
    # Display Cache State
    # --------------------------
    def display(self):
        current = self.head.next
        print("Cache:", end=" ")

        while current != self.tail:
            print(f"({current.key}:{current.value})", end=" ")
            current = current.next

        print()


# ==========================================
# Main Program (Testing)
# ==========================================
if __name__ == "__main__":

    print("=== LRU Cache Demo ===")

    cache = LRUCache(3)

    cache.put(1, "A")
    cache.put(2, "B")
    cache.put(3, "C")

    cache.display()

    print("Access Key 1:", cache.get(1))
    cache.display()

    print("Insert Key 4 (Should Remove LRU)")
    cache.put(4, "D")
    cache.display()

    print("Get Key 2 (Should be -1 if removed):", cache.get(2))