class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        new = None
        while head:
            if new is None:
                new = ListNode(head.val)
            else:
                new = ListNode(head.val, new)

            head = head.next

        return new
