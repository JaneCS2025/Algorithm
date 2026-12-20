def longestPalindrome2(s:str) -> str:
    best = ""

    def expand(left, right):
        while left>=0 and right<len(s) and s[left] == s[right]:
            left-=1
            right+=1
        return s[left+1:right]
    
    for i in range(len(s)):
        odd = expand(i,i)
        even = expand(i,i+1) 
        if len(odd)> len(best):
            best = odd
        if len(even)> len(best):
            best = even

    return best
        

print(longestPalindrome2("babad"))  # bab
print(longestPalindrome2("cbbd")) 