"""
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]

Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]
"""

# #way 1 
# def rotate(matrix):
#     top, bottom = 0, len(matrix)-1
#     left, right = 0, len(matrix[0])-1

#     newMatrix = []

#     while left <=right:
#         res = []

#         for c in range(bottom, top-1, -1):
#             res.append(matrix[c][left])

#         newMatrix.append(res)
#         left +=1
    
#     return newMatrix

# print(rotate([[1,2,3],[4,5,6],[7,8,9]]))
# print(rotate([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]))

# Time complexity - O(n^2)
# Space complexity - O(n^2)

#way 2

def rotate2(matrix):
    n = len(matrix)

    for i in range(n):
        for j in range(i+1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    

    for row in matrix:
        row.reverse() #O(n^2)
    
    return matrix
   
print(rotate2([[1,2,3],[4,5,6],[7,8,9]]))
print(rotate2([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]))

# Time Complexity O(n^2)
# Space Complexity O(1)
