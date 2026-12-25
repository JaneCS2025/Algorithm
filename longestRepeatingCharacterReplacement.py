"""
Example 1:

Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
Example 2:

Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating letters, which is 4.
There may exists other ways to achieve this answer too.

"""

from collections import defaultdict

def characterReplacement(s, k):
    left = 0
    best = 0
    count = defaultdict(int)
    maxf = 0

    for index, ch in enumerate(s):
        count[ch]+=1
        maxf = max(maxf, count[ch])

        while (index-left+1 - maxf) > k:
            count[s[left]] -=1
            left +=1

        best = max(best, index-left+1)
    
    return best

#Time O(n)
#Space O(1)

print(characterReplacement("ABAB", 2)) #4 - window size
print(characterReplacement("AABABBA", 1)) #4 - window size
