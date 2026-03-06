class HashNode:
    def __init__(self, key):
        self.key = key
        self.next = None


class HashSet:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.size = 0
        self.bucket = [None] * self.capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def add(self, key):
        index = self._hash(key)
        head = self.bucket[index]

        while head:
            if head.key == key:
                return
            head = head.next

        new_node = HashNode(key)
        new_node.next = self.bucket[index]
        self.bucket[index] = new_node
        self.size += 1

    def remove(self, key):
        index = self._hash(key)
        head = self.bucket[index]
        prev = None

        while head:
            if head.key == key:
                if prev:
                    prev.next = head.next
                else:
                    self.bucket[index] = head.next
                self.size -= 1
                return True
            prev = head
            head = head.next

        return False

    def contains(self, key):
        index = self._hash(key)
        head = self.bucket[index]

        while head:
            if head.key == key:
                return True
            head = head.next

        return False

    def display(self):
        for i in range(self.capacity):
            print(f"Bucket {i}:", end=" ")
            head = self.bucket[i]
            while head:
                print(f"{head.key} ->", end=" ")
                head = head.next
            print("None")


# ===== Main Program =====
if __name__ == "__main__":
    print("=== HashSet Demo ===")
    hs = HashSet()

    hs.add("Apple")
    hs.add("Banana")
    hs.add("Mango")

    hs.display()

    print("Contains Mango:", hs.contains("Mango"))
    print("Remove Banana:", hs.remove("Banana"))

    hs.display()