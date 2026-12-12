"""
Given a grid of robot positions, indicate if it is a valid time series
for the number of robots specified if robots can only travel
up to 1 index further than their position 1 step before.

Input format: an array of arrays, of which each index can be 0 or 1.
An index corresponds to the physical location which is either occupied by a robot (1) or empty (0)

Ex:
Grid: [[1,0,0,1],[0,1,1,0]] is a valid time series for 2 robots because
the first robot moved from index 0 to index 1 and robot 2 moved from index 3 to index 2)

Grid: [[1,0,0,0,1],[1,0,1,0,0]] is not valid because the second robot
started at index 4 but did not have a valid position on the next step

1 1 0 0
1 0 0 1
"""

def isValidPosition(grid, robots):
    for row in grid:
        if sum(row) != robots:
            return False

    for prevRow, currRow in zip(grid, grid[1:]):
        print("Prev row:", prevRow, "Curr row:", currRow)
        prev = [i for i, v in enumerate(prevRow) if v==1]
        curr = [i for i, v in enumerate(currRow) if v==1]

    for a,b in zip(prev, curr):
        if abs(a-b) > 1:
            return False
    return True

grid1 = [[1,0,0,1],[0,1,1,0]]
grid2 = [[1,0,0,0,1],[1,0,0,1,0]]
robots = 2

print(isValidPosition(grid1, 2))
print(isValidPosition(grid2, 2))

# knowledge capture: zip and enumerate functions in Python
#zip 
a = ("John", "Charles", "Mike")
b = ("Jenny", "Christy", "Monica")

x = zip(a, b)
print(list(x))  # [('John', 'Jenny'), ('Charles', 'Christy'), ('Mike', 'Monica')]

# enumerate
c = ["apple", "banana", "cherry"]
for index, value in enumerate(c):
    print(index, value)  # 0 apple, 1 banana, 2 cherry


x = ('apple', 'banana', 'cherry')
y = enumerate(x)
print(list(y))
