# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        newGroup=head
        for _ in range(k):
            if not newGroup:
                return head
            newGroup=newGroup.next
        temp=head
        prev=newGroup
        while temp is not newGroup:
            nxt=temp.next
            temp.next=prev
            prev=temp
            temp=nxt
        head.next=self.reverseKGroup(newGroup,k)
        return prev