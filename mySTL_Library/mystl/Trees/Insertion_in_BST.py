class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# PreOrder Traversal
def pre_order_traversal(root):
    if root is not None:
        print(root.data, end=" ")
        pre_order_traversal(root.left)
        pre_order_traversal(root.right)

# InOrder Traversal
def in_order_traversal(root):
    if root is not None:
        in_order_traversal(root.left)
        print(root.data, end=" ")
        in_order_traversal(root.right)

# PostOrder Traversal
def post_order_traversal(root):
    if root is not None:
        post_order_traversal(root.left)
        post_order_traversal(root.right)
        print(root.data, end=" ")

# Check if BST
def is_bst(root, prev=[None]):
    if root is not None:
        if not is_bst(root.left, prev):
            return False
        if prev[0] is not None and root.data <= prev[0].data:
            return False
        prev[0] = root
        return is_bst(root.right, prev)
    else:
        return True

# Iterative Search
def search_iter(root, key):
    while root is not None:
        if key == root.data:
            return root
        elif key < root.data:
            root = root.left
        else:
            root = root.right
    return None

# Insert into BST
def insert(root, key):
    prev = None
    current = root
    while current is not None:
        prev = current
        if key == current.data:
            print(f"Cannot insert {key}, already present in tree")
            return
        elif key < current.data:
            current = current.left
        else:
            current = current.right
    
    new_node = Node(key)
    if key < prev.data:
        prev.left = new_node
    else:
        prev.right = new_node

# Main Code
if __name__ == "__main__":
    # Constructing the BST
    p = Node(5)
    p1 = Node(3)
    p2 = Node(6)
    p3 = Node(1)
    p4 = Node(4)

    p.left = p1
    p.right = p2
    p1.left = p3
    p1.right = p4

    # Insert 11
    insert(p, 11)
    print(p.right.right.data)  # Should print 11

    # Optional: test traversals
    print("PreOrder: ", end="")
    pre_order_traversal(p)
    print("\nInOrder: ", end="")
    in_order_traversal(p)
    print("\nPostOrder: ", end="")
    post_order_traversal(p)
    print("\nIs BST?", is_bst(p))