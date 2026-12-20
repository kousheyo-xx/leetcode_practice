# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head
        temp=head
        n=1
        while temp.next:
            n+=1
            temp=temp.next
        temp.next=head
        k%=n
        for i in range(n-k):
            temp=temp.next
        head=temp.next
        temp.next=None
        return head