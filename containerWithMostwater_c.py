"""
https://leetcode.com/problems/container-with-most-water/description/
brute force to solve this problem

Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.

Example 2:

Input: height = [1,1]
Output: 1

"""

# way1
# def maxArea(height):
 
#     maxArea = 0

#     for i in range(len(height)):
#         for j in range(i+1, len(height)):
#             currArea = (j-i)*min(height[j], height[i])
#             maxArea= max(maxArea, currArea)
    
#     return maxArea

# print(maxArea([1,8,6,2,5,4,8,3,7]))
# print(maxArea([1,1]))

#Time complexity - O(n^2)
#Space complexity - O(1)

#way2
def maxArea(height):
 
    maxArea = 0
    left, right = 0, len(height) -1

    while left < right:
        hi = min(height[left], height[right])
        width = right - left

        area = width * hi

        maxArea = max(maxArea, area)

        if height[left] < height[right]:
            left+=1
        
        else:
            right-=1
    
    return maxArea

print(maxArea([1,8,6,2,5,4,8,3,7]))
print(maxArea([1,1]))


