class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        if len(a)>len(b):
            a, b = b, a
        
        size = len(a) + len(b)
        mid = size // 2
        l, r = 0, len(a)-1

        while True:
            ai = (l+r)//2
            bi = mid - (ai+1) -1

            a_curr = a[ai] if ai >= 0 else float('-inf')
            b_curr = b[bi] if bi >= 0 else float('-inf')
            a_next = a[ai+1] if ai+1 < len(a) else float('inf')
            b_next = b[bi+1] if bi+1 < len(b) else float('inf')

            if a_curr > b_next:
                r = ai - 1
            elif b_curr > a_next:
                l = ai + 1
            else:
                if size%2:
                    return min(a_next, b_next)
                else:
                    return (max(a_curr, b_curr)+min(a_next, b_next))/2