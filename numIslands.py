"""
Example 1:

Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
Example 2:

Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
"""

def numIslands(grid:List[List[str]]) -> int:
    if not grid:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    def dfs(r, c):
        if r <0 or r>=rows or c<0 or c>=cols:
            return
        if grid[r][c]!='1':
            return
        grid[r][c] = '0'

        dfs(r+1, c)
        dfs(r-1, c)
        dfs(r, c+1)
        dfs(r, c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c]=='1':
                count+=1
                dfs(r,c)
    
    return count


grid=[
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
] 

print(numIslands(grid))
