from typing import Optional

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        viewed = set()
        while head:
            if head.next in viewed:
                return True
            viewed.add(head)
            head = head.next

        return False

n3 = ListNode(3)
n2 = ListNode(2)
n0 = ListNode(0)
n4 = ListNode(4)

n3.next = n2
n2.next = n0
n0.next = n4
n4.next = n2

s = Solution()
print(s.hasCycle(n3))