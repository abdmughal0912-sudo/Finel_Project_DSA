class HashNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashMap:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.size = 0
        self.bucket = [None] * self.capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        index = self._hash(key)
        head = self.bucket[index]

        while head:
            if head.key == key:
                head.value = value
                return
            head = head.next

        new_node = HashNode(key, value)
        new_node.next = self.bucket[index]
        self.bucket[index] = new_node
        self.size += 1

    def get(self, key):
        index = self._hash(key)
        head = self.bucket[index]

        while head:
            if head.key == key:
                return head.value
            head = head.next

        return None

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

    def display(self):
        for i in range(self.capacity):
            print(f"Bucket {i}:", end=" ")
            head = self.bucket[i]
            while head:
                print(f"({head.key}:{head.value}) ->", end=" ")
                head = head.next
            print("None")


# ===== Main Program =====
if __name__ == "__main__":
    print("=== HashMap Demo ===")
    hm = HashMap()

    hm.put("Ali", 90)
    hm.put("Sara", 95)
    hm.put("Ahmed", 85)

    hm.display()

    print("Get Sara:", hm.get("Sara"))
    print("Remove Ahmed:", hm.remove("Ahmed"))

    hm.display()