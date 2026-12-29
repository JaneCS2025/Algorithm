"""
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]

Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]

"""

def spiralOrder(matrix):
    res = []
    top, bottom = 0, len(matrix)-1
    left, right = 0, len(matrix[0]) - 1

    while top <=bottom and left <=right:
        #left to right
        for c in range(left, right+1):
            res.append(matrix[top][c])
        
        top +=1

        #top to bottom
        for r in range(top, bottom+1):
            res.append(matrix[r][right])
        
        right -=1

        #right to left
        if top <= bottom:
            for c in range(right, left-1, -1):
                res.append(matrix[bottom][c])
            
            bottom-=1

        #bottom to top
        if left <= right:
            for r in range(bottom, top-1, -1):
                res.append(matrix[r][left])
            
            left +=1
    
    return res

print(spiralOrder([[1,2,3],[4,5,6],[7,8,9]]))
print(spiralOrder([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]))
print(spiralOrder([[1,2,3]]))
print(spiralOrder([[1],[2],[3]]))