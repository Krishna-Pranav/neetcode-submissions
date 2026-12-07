# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        def merge(l1, l2):
            head = cur = ListNode(-1)
            while l1 and l2:
                if l1.val < l2.val:
                    cur.next = l1
                    l1 = l1.next
                else:
                    cur.next = l2
                    l2 = l2.next
                cur = cur.next
            if l1:
                cur.next = l1
            elif l2:
                cur.next = l2
            return head.next

        while len(lists)>1:
            i = 0
            mergeList = []
            while i < i+1 < len(lists):
                mergeList.append(merge(lists[i], lists[i+1]))
                i += 2
            if len(lists)%2:
                mergeList.append(lists[-1])
            lists = mergeList
        return lists[0]