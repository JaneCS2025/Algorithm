"""
Product of Array Except Self
Example 1:

Input: nums = [1,2,3,4]
Output: [24,12,8,6]

Example 2:
Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]

"""

def productExceptSelf(nums: List[int]) -> List[int]:
    n = len(nums) #[2,3,4]
    ans = [1] * n

    prefix = 1
    for i in range(n):
        ans[i] = prefix # [1,1,1] #[1,2,1] #[1,2,6]
        prefix *= nums[i] #p=2  # p=6  # p=24

    suffix = 1
    for i in range(n - 1, -1, -1): # loop from the back 
        ans[i] *= suffix # [1,2,6], [1,8,6], [12,8,6]
        suffix *= nums[i] #4  #12  #24

    return ans

print(productExceptSelf([1,2,3,4]))
print(productExceptSelf([-1,1,0,-3,3]))