# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        odd=head
        even=head.next
        tempO,tempE=odd,even
        while tempO and tempE:
            if not tempE.next:
                break
            tempO.next=tempE.next
            tempO=tempO.next
            tempE.next=tempO.next
            tempE=tempE.next
        tempO.next=even
        return odd