# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        l = 0
        temp = head
        while temp:
            temp = temp.next
            l += 1
        n = l-n
        prev, cur, nxt = None, head, head.next
        for i in range(n):
            prev, cur, nxt = cur, nxt, nxt.next
        
        if prev:
            prev.next = nxt
        else:
            head = nxt
        return head