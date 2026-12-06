import math


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # def maxDepth(self, root: TreeNode | None) -> int:
    #     if root is None:
    #         return 0
    #     return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        queue = [root]
        depth = 0
        while queue:
            len_queue = len(queue)
            for _ in range(len_queue):
                v = queue.pop(0)
                if v.left:
                    queue.append(v.left)
                if v.right:
                    queue.append(v.right)

            depth += 1

        return depth

t = TreeNode(3)
t.left = TreeNode(9)
t.left.left = TreeNode(12)
t.right = TreeNode(20)
t.right.left = TreeNode(15)
t.right.right = TreeNode(7)

s = Solution()
print(s.maxDepth(t))