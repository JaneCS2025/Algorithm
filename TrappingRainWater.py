"""
Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
Example 2:

Input: height = [4,2,0,3,2,5]
Output: 9
"""

def trap(height):
    lp,rp = 0, len(height)-1
    leftmax = rightmax = 0
    water = 0
    
    while lp < rp:
        if height[lp] < height[rp]:
            leftmax = max(height[lp], leftmax)
            water += leftmax - height[lp]
            lp +=1
        else:
            rightmax = max(height[rp], rightmax)
            water += rightmax - height[rp]
            rp -=1

    return water


def trap1(height):
    lp,rp = 0, len(height)-1
    leftmax = rightmax = 0
    total = 0

    while lp < rp:
        if height[lp] < height[rp]:
            leftmax = max(leftmax, height[lp])
            total += leftmax - height[lp]
            lp +=1

        else:
            rightmax = max(rightmax, height[rp])
            total += rightmax - height[rp]
            rp -=1
    return total 


print(trap1([0,1,0,2,1,0,1,3,2,1,2,1]))
print(trap1([4,2,0,3,2,5]))