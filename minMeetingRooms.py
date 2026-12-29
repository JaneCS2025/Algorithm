"""
Given an array of meeting time intervals consisting of start and end times 
[[start_1, end_1], [start_2, end_2], ...] (start_i < end_i), 
find the minimum number of meeting rooms required. (0,8) and (8,10) can share one room

heap question
"""


import heapq

def minMeetingRooms(intervals):
    if not intervals:
        return 0
    
    intervals.sort(key = lambda x : x[0])

    rooms = []

    for start, end in intervals:
        if rooms and rooms[0] <=start:
            heapq.heappop(rooms)
        
        heapq.heappush(rooms, end)
    
    return len(rooms)

print(minMeetingRooms([[0,30],[5,10],[15,20]])) #2
print(minMeetingRooms([[7,10],[2,4]])) #1