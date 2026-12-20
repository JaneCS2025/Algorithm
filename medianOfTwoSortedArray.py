from typing import List

"""
Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.

The overall run time complexity should be O(log (m+n)).
Input: nums1 = [1,3], nums2 = [2]
Output: 2.00000
Explanation: merged array = [1,2,3] and median is 2.

Input: nums1 = [1,2], nums2 = [3,4]
Output: 2.50000
Explanation: merged array = [1,2,3,4] and median is (2 + 3) / 2 = 2.5.

"""

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # binary search on the shorter array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2     # how many numbers go on the left
        lo, hi = 0, m

        while lo <= hi:
            i = (lo + hi) // 2      # cut position in nums1
            j = half - i            # cut position in nums2

            left1  = nums1[i - 1] if i > 0 else float('-inf')
            right1 = nums1[i]     if i < m else float('inf')
            left2  = nums2[j - 1] if j > 0 else float('-inf')
            right2 = nums2[j]     if j < n else float('inf')

            if left1 <= right2 and left2 <= right1:
                # correct cut
                if (m + n) % 2 == 1:
                    return max(left1, left2)
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                hi = i - 1          # took too many from nums1
            else:
                lo = i + 1          # took too few from nums1

    
def findMedianSortedArrays2(nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        m, n = len(nums1), len(nums2)
        half = (m+n+1)//2
        lo, hi = 0, m

        while lo <= hi:
            i = (lo + hi) //2
            j = half - i

            left1 = nums1[i-1] if i >0 else float('-inf')
            right1 = nums1[i] if i <m else float('inf')
            left2 = nums2[j-1] if j >0 else float('-inf')
            right2 = nums2[j] if j <n else float('inf')

            if left1 <=right2 and left2 <=right1 :
                if (m+n)%2 == 1:
                    return max(left1, left2)
                return (max(left1, left2) + min(right1, right2))/2
            
            elif left1 > right2:
                hi = i-1
            else:
                lo = i+1



print(findMedianSortedArrays2([1,3], [2]))
print(findMedianSortedArrays2([1,2], [3,4]))