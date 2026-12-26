"""
Example 1:

Input: s = "()"

Output: true

Example 2:

Input: s = "()[]{}"

Output: true

Example 3:

Input: s = "(]"

Output: false

Example 4:

Input: s = "([])"

Output: true

Example 5:

Input: s = "([)]"

Output: false
"""
 
 
def isValid(s):
    pairs = {'}':'{', ']': '[', ')': '('}

    stack = []

    for ch in s:
        if ch in '{[(':
            stack.append(ch)
        else:
            if not stack or stack[-1]!= pairs[ch]:
                return False
            stack.pop()

    return not stack

print(isValid("()"))        # True
print(isValid("()[]{}"))    # True
print(isValid("(]"))        # False
print(isValid("([])"))      # True
print(isValid("([)]"))      # False