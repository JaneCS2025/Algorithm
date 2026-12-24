"""
Example 1:

Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
Example 2:

Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
Example 3:

Input: nums = [1], target = 0
Output: -1

"""

def search(nums, target):
    left, right = 0, len(nums) -1

    while left <= right:
        mid = (left + right)//2
        if nums[mid] == target:
            return mid
        
        if nums[left] <= nums[mid]:
            if nums[left] <= target <=nums[mid]:
                right=mid -1
            else:
                left = mid + 1
        
        else:
            if nums[mid] <=target <= nums[right]:
                left = mid + 1
            else:
                right=mid -1
    
    return -1


# mid < target, right > target - right half
# mid > target, right < target - left  - edge1
# mid

print(search([4,5,6,7,0,1,2], 0)) #4
print(search([4,5,6,7,0,1,2], 3)) #-1
print(search([1], 0)) #-1

