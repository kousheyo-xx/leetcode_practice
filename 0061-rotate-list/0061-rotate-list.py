# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head
        n=1
        tail=head
        while tail and tail.next:
            n+=1
            tail=tail.next
        tail.next=head
        k%=n
        for i in range(n-k):
            tail=tail.next
        head=tail.next
        tail.next=None
        return head
        
        