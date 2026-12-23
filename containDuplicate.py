"""
Example 1:

Input: nums = [1,2,3,1]

Output: true

Explanation:

The element 1 occurs at the indices 0 and 3.

Example 2:

Input: nums = [1,2,3,4]

Output: false

Explanation:

All elements are distinct.

Example 3:

Input: nums = [1,1,1,3,3,4,3,2,4,2]

Output: true
"""

def containsDuplicate(nums):
    d = {}

    for i in range(len(nums)):
        if nums[i] in d:
            return True
        d[nums[i]] = i
    
    return False

print(containsDuplicate([1,1,1,3,3,4,3,2,4,2]))