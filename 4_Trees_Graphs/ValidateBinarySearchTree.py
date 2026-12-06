# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        return self._is_valid_bst(root, -float('inf'), float('inf'))

    def _is_valid_bst(self, root, mn, mx):
        if root is None:
            return True

        if root.val <= mn or root.val >= mx:
            return False

        return self._is_valid_bst(root.left, mn, root.val) and self._is_valid_bst(root.right, root.val, mx)