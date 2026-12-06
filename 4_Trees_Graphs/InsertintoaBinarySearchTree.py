# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        while root:
            if root.val == val:
                return root
            elif root.val < val:
                root = root.right
            else:
                root = root.left

        return None

t = TreeNode(9)
t.left = TreeNode(5)
t.left.left = TreeNode(4)
t.left.right = TreeNode(6)
t.right = TreeNode(12)
t.right.left = TreeNode(10)

s = Solution()
r = s.searchBST(t, 12)
if r:
    print(r.val)
else:
    print(None)