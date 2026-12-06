# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        prev=None
        slow=head
        while slow:
            nxt=slow.next
            slow.next=prev
            prev=slow
            slow=nxt
        return prev