"""
Given an array of meeting time intervals consisting of start and end times [[start_1, end_1], [start_2, end_2], ...] (start_i < end_i), determine if a person could attend all meetings. 
The intervals may be provided in any order.

Example 1: intervals = [[0,30],[5,10],[15,20]]  → false  
Example 2: intervals = [[7,10],[2,4]] -> true
"""

def canAttendMeetings(intervals):
    intervals.sort(key = lambda x: x[0])

    for i in range(len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:
            return False
    
    return True


print(canAttendMeetings([[0,30],[5,10],[15,20]]))
print(canAttendMeetings([[7,10],[2,4]]))