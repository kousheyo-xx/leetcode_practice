# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        slow,fast=head,head
        prev=None
        while fast and fast.next:
            prev=slow
            slow=slow.next
            fast=fast.next.next
        if fast:
            prev=slow
            slow=slow.next
        prev.next=None
        head=self.sortList(head)
        slow=self.sortList(slow)
        head=self.mergeSort(head,slow)
        return head
    def mergeSort(self,list1,list2):
        dummy=ListNode(0,None)
        temp=dummy
        while list1 and list2:
            if list1.val<=list2.val:
                temp.next=list1
                list1=list1.next
            else:
                temp.next=list2
                list2=list2.next
            temp=temp.next
        temp.next=list1 if list1 else list2
        return dummy.next
