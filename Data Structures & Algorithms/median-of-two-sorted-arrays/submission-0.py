class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1          

        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2
        lo, hi = 0, m
        INF = float('inf')

        while lo <= hi:
            i = (lo + hi) // 2                   
            j = half - i                         

            L1 = nums1[i - 1] if i > 0 else -INF
            R1 = nums1[i]     if i < m else  INF
            L2 = nums2[j - 1] if j > 0 else -INF
            R2 = nums2[j]     if j < n else  INF

            if L1 <= R2 and L2 <= R1:           
                if (m + n) % 2:
                    return float(max(L1, L2))
                return (max(L1, L2) + min(R1, R2)) / 2
            elif L1 > R2:
                hi = i - 1                       
            else:
                lo = i + 1                       