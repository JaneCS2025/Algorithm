"""
Example 1:

Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
Example 2:

Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
Example 3:

Input: nums = [1,0,1,2]
Output: 3

"""

# Time complexity requirement O(n)
# Space complexity O(1)
def longestConsecutive(nums):
    best = 0
    se = set(nums)
    length = 0

    for num in se:
        if num-1 not in se:
            length = 1
        
        while num + length in se:
            length +=1
        
        best = max(best, length)
    
    return best

print(longestConsecutive([100,4,200,1,3,2]))
print(longestConsecutive([0,3,7,2,5,8,4,6,0,1]))
print(longestConsecutive([1,0,1,2]))