# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        mid=head
        fast=head
        prev=None
        while fast and fast.next:
            prev=mid
            mid=mid.next
            fast=fast.next.next
        prev.next=None
        head=self.sortList(head)
        mid=self.sortList(mid)
        return self.mergeSort(head,mid)
    
    def mergeSort(self,head,mid):
        dummy=ListNode(0,None)
        temp=dummy
        while head and mid:
            if head.val<=mid.val:
                temp.next=head
                head=head.next
            else:
                temp.next=mid
                mid=mid.next
            temp=temp.next
        temp.next=head if head else mid
        return dummy.next
