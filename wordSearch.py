
"""
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
Output: true

Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
Output: true

Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
Output: false

"""

def exist(board, word):
    rows, cols = len(board), len(board[0])

    def dfs(r,c,i):
        if i == len(word):
            return True
        
        if r <0 or r >=rows or c <0 or c>=cols:
            return False

        if board[r][c] != word[i]:
            return False
        
        temp = board[r][c]
        board[r][c] = '#'
        found = dfs(r-1, c, i+1) or dfs(r+1, c, i+1) or  dfs(r, c+1, i+1) or dfs(r, c-1, i+1)
        board[r][c] = temp

        return found
    
    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    
    return False
    

board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
word = "ABCCED"
print(exist(board, word))

board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
word = "ABCB"

print(exist(board, word))
