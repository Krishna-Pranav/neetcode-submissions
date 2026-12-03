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
        d = {}
        temp = head
        while temp:
            d[temp] = Node(temp.val)
            temp = temp.next
        for k in d.keys():
            if k.next in d:
                d[k].next = d[k.next]
            if k.random in d:
                d[k].random = d[k.random]
        return list(d.values())[0]