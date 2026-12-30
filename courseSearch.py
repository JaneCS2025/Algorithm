"""
Example 1:

Input: numCourses = 2, prerequisites = [[1,0]]
Output: true
Explanation: There are a total of 2 courses to take. 
To take course 1 you should have finished course 0. So it is possible.
Example 2:

Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: false
Explanation: There are a total of 2 courses to take. 
To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.
"""

# numCourses = 2, prerequisites = [[1,0]]
from collections import defaultdict

def canFinish(numCourses, prerequisites):
    graph = defaultdict(list)
    # graph = {0: [1]}

    for course, pre in prerequisites:
        graph[pre].append(course)

    state = [0]*numCourses #[0,0]

    def dfs(c):  # dfs(0) -> dfs(1)
        state[c] = 1 #[1,0]
        for nxt in graph[c]:
            if state[nxt] == 1:
                return False       
            if state[nxt] ==0 and not dfs(nxt): #state[1] = 0 and get into dfs(1) -> then get back to dfs(0) again
                return False
        state[c] = 2
        return True
    
    return all(state[c] !=0 or dfs(c) for c in range(numCourses))