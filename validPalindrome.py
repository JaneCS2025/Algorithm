"""
Example 1:

Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
Example 2:

Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
Example 3:

Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.

"""

s="A man, a plan, a canal: Panama"

#way1
def isPalindrome(s):
    s = ''.join(ch.lower() for ch in s if ch.isalnum())
    left, right = 0, len(s) -1

    while left < right:
        if s[left] != s[right]:
            return False
        left+=1
        right-=1
    
    return True

#Way2
def isPalindrome2(s):
    s = ''.join(ch.lower() for ch in s if ch.isalnum())
    return s == s[::-1]


def isPalindrome3(s):
    s = ''.join(ch.lower() for ch in s if ch.isalnum())
    return s==s[::-1]

# print(isPalindrome2("A man, a plan, a canal: Panama"))
# print(isPalindrome2("race a car"))
