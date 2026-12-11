"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head
        temp=head
        while temp:
            copy=Node(temp.val,temp.next,None)
            temp.next=copy
            temp=copy.next
        temp=head
        while temp:
            if temp.random:
                temp.next.random=temp.random.next
            temp=temp.next.next
        copyHead=head.next
        copy=copyHead
        while copy.next and copy.next.next:
            copy.next=copy.next.next
            copy=copy.next
        return copyHead

