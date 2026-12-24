"""
Example 1:

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.
Example 2:

Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.
Example 3:

Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.
"""

def threeSum(nums):
    nums.sort()
    n = len(nums)
    output = []

    for i in range(n):
        if i>0 and nums[i] == nums[i-1]:
            continue  # Skip duplicate and compare current number and previous number
        
        if nums[i] > 0:
            break
        
        left, right = i+1, n-1
        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s==0:
                output.append([nums[i], nums[left], nums[right]])
                left +=1
                right -=1
                while left <right and nums[left] == nums[left-1]:
                    left+=1
                
                while left <right and nums[right] == nums[right+1]:
                    right-=1

            
            elif s>0:
                right -=1
            
            else:
                left +=1

    return output

print(threeSum([-1,0,1,2,-1,-4]))    
print(threeSum([0,1,1])) 
print(threeSum([0,0,0]))                   

