# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy=ListNode(0,head)
        l,r=dummy,dummy
        for _ in range(left-1):
            l=l.next
        st=l.next
        for _ in range(right):
            r=r.next
        end=r
        r=r.next
        temp=st
        prev=r
        while temp is not r:
            nxt=temp.next
            temp.next=prev
            prev=temp
            temp=nxt
        l.next=prev
        return dummy.next