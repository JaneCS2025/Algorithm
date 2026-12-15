from collections import deque, defaultdict

"""
Input: numCourses = 2, prerequisites = [[1,0]]
Output: [0,1]
Explanation: There are a total of 2 courses to take. To take course 1 you should have finished course 0. So the correct course order is [0,1].
Example 2:

Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,2,1,3]
Explanation: There are a total of 4 courses to take. To take course 3 you should have finished both courses 1 and 2. Both courses 1 and 2 should be taken after you finished course 0.
So one correct course order is [0,1,2,3]. Another correct ordering is [0,2,1,3].
Example 3:

Input: numCourses = 1, prerequisites = []
Output: [0]

"""

# topological sort magic
def findOrder(numCourses, prerequisites):
    graph = defaultdict(list)
    indegree = [0]*numCourses #[0,0,0,0]

    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] +=1 #[0,1,1,2]

    """
    graph = {
     0: [1,2],
     1: [3],
     2: [3]    
    }
    
    """

    queue = deque(i for i in range(numCourses) if indegree[i]==0)
    order = []

    while queue:
        curr = queue.popleft()
        order.append(curr)
        
        for nxt in graph[curr]:
            indegree[nxt]-=1

            if indegree[nxt] ==0:
                queue.append(nxt)
    
    return order if len(order) == numCourses else []


def findOrder2(numCourses, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * numCourses

    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] +=1
    
    queue = deque(i for i in range(numCourses) if indegree[i] == 0)
    output = []

    while queue:
        curr = queue.popleft()
        output.append(curr)

        for nxt in graph[curr]:
            indegree[nxt] -=1

            if indegree[nxt] == 0:
                queue.append(nxt)
    
    return output if len(output) == numCourses else []



print(findOrder2(1, []))
#print(findOrder2(4, [[1,0],[2,0],[3,1],[3,2]]))