"""
Example 1:

Input:
 nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.
Example 2:

Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.

"""

def maxProduct(nums):
    best = 0
    curr_min = nums[0]
    curr_max = nums[0]

    for num in nums[1:]:
        if num < 0:
           curr_min, curr_max =  curr_max, curr_min
        
        curr_max = max(num, curr_max*num) 
        curr_min = min(num, curr_min * num)
        best = max(best, curr_max)

    return best

print(maxProduct([2,3,-2,4]))