# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy=ListNode(0,head)
        st,end=dummy,dummy
        for _ in range(left-1):
            st=st.next
        l=st.next
        for _ in range(right):
            end=end.next
        r=end
        end=end.next
        prev=end
        temp=l
        while temp is not end:
            nxt=temp.next
            temp.next=prev
            prev=temp
            temp=nxt
        st.next=prev
        return dummy.next