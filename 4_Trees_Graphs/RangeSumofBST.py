# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        sm = 0
        for val in self._inorder(root):
            if low <= val <= high:
                sm += val

        return sm

    def _inorder(self, root):
        if root is None:
            return []

        return self._inorder(root.left) + [root.val] + self._inorder(root.right)