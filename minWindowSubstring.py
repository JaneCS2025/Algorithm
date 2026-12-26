"""
Example 1:

Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
Example 2:

Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.
Example 3:

Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.

"""

from collections import Counter, defaultdict

def minWindow(s,t):
    if not s or not t:
        return ""
    
    need = Counter(t)
    required = len(need)
    have = defaultdict(int)
    formed = 0

    left = 0
    best_len = float('inf')
    best_l = 0

    for right, ch in enumerate(s):
        if ch in need:
            have[ch] +=1

            if have[ch] == need[ch]:
                formed +=1
        
        while formed == required:
            if right - left +1 < best_len:
                best_len = right - left +1
                best_l = left
            
            c = s[left]
            if c in need:
                if have[c] == need[c]:
                    formed -=1
                have[c] -=1
            left +=1
    
    return '' if best_len == float('inf') else s[best_l : best_l + best_len ]

print(minWindow("ADOBECODEBANC", "ABC"))
print(minWindow("a", "a"))
print(minWindow("a", "aa"))