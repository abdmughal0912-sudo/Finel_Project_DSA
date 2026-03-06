class HashNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

    def display(self):
        print("Key:", self.key)
        print("Value:", self.value)
        print("Next:", self.next)


# ===== Main Program =====
if __name__ == "__main__":
    print("=== HashNode Demo ===")
    node = HashNode("Ali", 95)
    node.display()