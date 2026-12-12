"""
Given a string, reorganize it so that no two adjacent characters are the same.

Input format: a string consisting of lowercase letters.

Ex:
Input: "aab"
Output: "aba"

Input: "aaab"
Output: ""
"""

import heapq
from collections import Counter

def reOrganizeString(s):
    if len(s) < 2:
      return ""
    
    count = Counter(s)
    if (max(count.values())> (len(s) + 1)//2):
        return ""

    heap = [(-count, ch) for ch, count in count.items()]
    heapq.heapify(heap)
    
    res = []
    prevCount, prevCh = 0, ''

    while heap:
        count, ch = heapq.heappop(heap)
        res.append(ch)

        if prevCount < 0:
            heapq.heappush(heap, (prevCount, prevCh))
        
        count +=1
        prevCount, prevCh = count, ch
    
    return ''.join(res)


# print(reOrganizeString('aaab'))

# knowledge review
#Counter
from collections import Counter
c = Counter(["Emil", "Tobias", "Emil"])
print(c)

#heappush
tasks = []
heapq.heappush(tasks, (2, "Write docs"))
heapq.heappush(tasks, (1, "Fix critical bug"))
heapq.heappush(tasks, (3, "Refactor code"))
print(heapq.heappop(tasks))  # Output: (1, 'Fix critical bug')


#heappop
import heapq
nums = [5, 1, 8, 3]
heapq.heapify(nums)  # Convert list into a min-heap in-place: [1, 3, 8, 5]
smallest = heapq.heappop(nums)
print(smallest)  # Output: 1
print(nums) 






