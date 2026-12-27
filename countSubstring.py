"""
Input: s = "abc"
Output: 3
Explanation: Three palindromic strings: "a", "b", "c".
Example 2:

Input: s = "aaa"
Output: 6
Explanation: Six palindromic strings: "a", "a", "a", "aa", "aa", "aaa".


"""

def countSubstrings(s):
    count = 0

    def expand(left, right):
        nonlocal count
        while left >=0 and right <len(s) and s[left] == s[right]:
            left -=1
            right +=1
            count +=1
    
    for i in range(len(s)):
        odd = expand(i, i)
        even = expand(i, i+1)

    return count


print(countSubstrings("abc"))   # 3，只有三个单字符
print(countSubstrings("aaa"))   # 6
print(countSubstrings("abba"))  # 6: a, b, b, a, bb, abba