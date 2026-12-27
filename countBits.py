"""
Example 1:

Input: n = 2
Output: [0,1,1]
Explanation:
0 --> 0
1 --> 1
2 --> 10
Example 2:

Input: n = 5
Output: [0,1,1,2,1,2]
Explanation:
0 --> 0
1 --> 1
2 --> 10
3 --> 11
4 --> 100
5 --> 101

"""

def countBits(n):
    ans = [0] * (n+1)
    for i in range(1, n+1):
        ans[i] = ans[i & (i-1)] + 1
    
    return ans

print(countBits(5)) # [0, 1, 1, 2, 1, 2]  
print(countBits(8)) # [0, 1, 1, 2, 1, 2, 2, 3, 1]