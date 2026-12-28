"""
Example 1:

Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
Example 2:

Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
Explanation: Because the new interval [4,8] overlaps with [3,5],[6,7],[8,10].

"""

def insert(intervals, newInterval):
    res = []

    i, n = 0, len(intervals)

    while i < n and intervals[i][1] < newInterval[0]:
        res.append(intervals[i])
        i+=1


    while i < n and intervals[i][0] <= newInterval[0]:
        newInterval[0] = min(intervals[i][0], newInterval[0])
        newInterval[1] = max(intervals[i][1], newInterval[1])
        i+=1
    
    res.append(newInterval)

    while i <n:
        res.append(intervals[i])
        i+=1
    
    return res

print(insert([[1,3],[6,9]], [2,5]))
print(insert([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8]))