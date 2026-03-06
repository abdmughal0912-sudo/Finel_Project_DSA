class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def create_node(data):
    return Node(data)


def pre_order_traversal(root):
    if root is not None:
        print(root.data, end=" ")
        pre_order_traversal(root.left)
        pre_order_traversal(root.right)


def post_order_traversal(root):
    if root is not None:
        post_order_traversal(root.left)
        post_order_traversal(root.right)
        print(root.data, end=" ")


def in_order_traversal(root):
    if root is not None:
        in_order_traversal(root.left)
        print(root.data, end=" ")
        in_order_traversal(root.right)


p = create_node(4)
p1 = create_node(1)
p2 = create_node(6)
p3 = create_node(5)
p4 = create_node(2)

p.left = p1
p.right = p2
p1.left = p3
p1.right = p4

print("Preorder:")
pre_order_traversal(p)

print("\nPostorder:")
post_order_traversal(p)

print("\nInorder:")
in_order_traversal(p)