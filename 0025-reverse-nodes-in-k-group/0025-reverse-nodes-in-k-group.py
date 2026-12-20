# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head
        kGroup=head
        for _ in range(k):
            if not kGroup:
                return head
            kGroup=kGroup.next
        prev=kGroup
        temp=head
        while temp is not kGroup:
            nxt=temp.next
            temp.next=prev
            prev=temp
            temp=nxt
        head.next=self.reverseKGroup(kGroup,k)
        return prev