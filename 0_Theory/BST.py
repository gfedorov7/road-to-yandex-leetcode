class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def search(root, value):
    node = root
    while node:
        if node.value == value:
            return node
        node = node.left if node.value > value else node.right
    return None

def search_recursive(node, value):
    if not node or node.value == value:
        return node
    if value < node.value:
        return search_recursive(node.left, value)
    return search_recursive(node.right, value)

def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node

def insert_iterative(root, value):
    new_node = Node(value)
    if root is None:
        return new_node
    node = root
    while True:
        if value == node.value:
            return root
        if value < node.value:
            if node.left is None:
                node.left = new_node
                return root
            node = node.left
        else:
            if node.right is None:
                node.right = new_node
                return new_node
            node = node.right

def find_min(node):
    while node.left is not None:
        node = node.left
    return node

def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = delete(node.left, value)
    elif value > node.value:
        node.right = delete(node.right, value)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        successor = find_min(node.right)
        node.value = successor.value
        node.right = delete(node.right, successor.value)
    return node

def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)

def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)

def postorder(node):
    if node is None:
        return []
    return preorder(node.left) + preorder(node.right) + [node.value]

def level_order(node):
    if node is None:
        return []

    result = []
    queue = [node]

    while queue:
        node = queue.pop(0)
        result.append(node.value)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result

def inorder_iterative(node):
    result = []
    stack = []
    current = node

    while current or stack:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        result.append(current.value)

        current = current.right

    return result

def preorder_iterative(node):
    if node is None:
        return []

    result = []
    stack = [node]

    while stack:
        node = stack.pop()
        result.append(node.value)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return result

def get_height(node):
    if node is None:
        return -1
    return 1 + max(get_height(node.left), get_height(node.right))

def is_valid_bst(node, mn, mx):
    if node is None:
        return True

    if node.value <= mn or node.value >= mx:
        return False

    return is_valid_bst(node.left, mn, node.value) and is_valid_bst(node.right, node.value, mx)

root = None
for value in (8, 3, 10, 1, 6, 14, 4, 7, 13):
    root = insert(root, value)

root = delete(root, 13)  # лист
print(inorder(root))     # [1, 3, 4, 6, 7, 8, 10, 14]

root = delete(root, 10)  # один потомок
print(inorder(root))     # [1, 3, 4, 6, 7, 8, 14]

root = delete(root, 3)   # два потомка
print(inorder(root))     # [1, 4, 6, 7, 8, 14]
print(root.left.value)   # 4

print(preorder(root))
print(postorder(root))
