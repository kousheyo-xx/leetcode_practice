# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        odd,even=head,head.next
        o,e=odd,even
        while o and e:
            if not e.next:
                break
            o.next=e.next
            o=o.next
            e.next=o.next
            e=e.next
        o.next=even
        return odd
            