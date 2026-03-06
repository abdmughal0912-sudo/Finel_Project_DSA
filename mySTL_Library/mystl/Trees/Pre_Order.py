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


p = create_node(12)
p1 = create_node(12)
p2 = create_node(17)
p3 = create_node(11)
p4 = create_node(31)
p5 = create_node(27)
p6 = create_node(12)

p.left = p1
p.right = p2
p1.left = p3
p1.right = p4
p2.left = p5
p2.right = p6

pre_order_traversal(p)