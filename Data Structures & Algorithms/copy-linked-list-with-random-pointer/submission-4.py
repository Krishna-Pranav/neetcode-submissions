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
            return None
        cur = head
        while cur:
            new = Node(cur.val)
            temp = cur.next
            cur.next = new
            new.next = temp
            cur = temp
        
        cur = head
        while cur:
            if cur.random:
                cur.next.random = cur.random.next
            cur = cur.next.next
        newHead = head.next
        cur = head
        while cur:
            temp = cur.next.next
            new = cur.next
            if temp:
                new.next = temp.next
            cur.next = temp
            cur = temp
        
        return newHead