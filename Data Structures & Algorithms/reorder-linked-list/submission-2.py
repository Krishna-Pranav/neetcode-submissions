# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None

        def reverse(head):
            if not head or not head.next:
                return head
            cur, nex = head, None
            while cur:
                temp = cur.next
                cur.next = nex
                nex = cur
                cur = temp
            return nex

        second = reverse(second)
        first = head
        while second:
            first_next = first.next
            second_next = second.next

            first.next = second
            second.next = first_next
            
            first = first_next
            second = second_next
        return