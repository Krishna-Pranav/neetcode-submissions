# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        head = None
        cur = head
        while l1 or l2:
            val = carry
            if l1:
                val += l1.val
            if l2:
                val += l2.val
            carry = val//10
            val %= 10
            if not head:
                head = ListNode(val)
                cur = head
            else:
                cur.next = ListNode(val)
                cur = cur.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        if carry > 0:
            cur.next = ListNode(carry)
        return head