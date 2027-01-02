"""
Example 1:

Input: n = 5, edges = [[0,1],[1,2],[3,4]]
Output: 2
Example 2:

Input: n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]
Output: 1

"""

from collections import deque, defaultdict

def countComponents(n, edges):
    graph = defaultdict(list)

    for a,b in edges:
        graph[a].append(b)
        graph[b].append(a)
    
    seen = set()
    count = 0

    for start in range(n):
        if start in seen:
            continue
        count +=1
        q = deque([start])
        seen.add(start)
        while q:
            node = q.popleft()
            for nxt in graph[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
            
    return count


    
