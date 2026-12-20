"""
Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

Input: s = "abba"
Output: 2
return 'ab'

without left = max(left, last_seen[ch]+1)
right=0, ch='a': left=0, window="a",  best=1
right=1, ch='b': left=0, window="ab", best=2
right=2, ch='b': 'b' duplicate, last time is index 1
                 left = 1 + 1 = 2, window="b", best=2
right=3, ch='a': 'a' shows before and last time is in index 0
                 left = 0 + 1 = 1, window="bba", best=3
"""

def lengthOfLongestSubstring(s):
    last_seen = {}
    left = 0
    best =0

    for right, ch in enumerate(s):
        if ch in last_seen:
            left = max(left, last_seen[ch]+1) # left pointer can only move forward and never jump back
        
        last_seen[ch] = right
        best = max(best, right-left+1)
    
    return best

print(lengthOfLongestSubstring("abcabcbb")) #3
print(lengthOfLongestSubstring("bbbbb")) #1
print(lengthOfLongestSubstring("pwwkew")) #3
print(lengthOfLongestSubstring("abba")) #2