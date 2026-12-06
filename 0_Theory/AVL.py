class Node:
    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key) -> None:
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

def height(node: Node):
    return node.height if node else 0

def balance_factor(node: Node) -> int:
    return height(node.left) - height(node.right)

def update_height(node: Node) -> None:
    node.height = 1 + max(height(node.left), height(node.right))

def rotate_right(z: Node) -> Node:
    y = z.left
    z.left = y.right
    y.right = z

    update_height(z)
    update_height(y)
    return y

def rotate_left(z: Node) -> Node:
    y = z.right
    z.right = y.left
    y.left = z

    update_height(z)
    update_height(y)
    return y

def insert(node: Node | None, key) -> Node:
    if node is None:
        return Node(key)

    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node

    update_height(node)
    balance = balance_factor(node)

    if balance > 1:
        if key > node.left.key:
            node.left = rotate_left(node.left)
        return rotate_right(node)

    if balance < -1:
        if key < node.right.key:
            node.right = rotate_right(node.right)
        return rotate_left(node)

    return node

def inorder(node: Node) -> list:
    if node is None:
        return []

    return inorder(node.left) + [node.key] + inorder(node.right)

root = None
for i in [1, 2, 3, 4, 5]:
    root = insert(root, i)

print(inorder(root))
print(root.key)
print(height(root))
