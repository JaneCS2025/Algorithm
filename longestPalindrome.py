class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = ""  # 目前找到的最长回文

        def expand(left, right):
            # 左右字符相同，就继续向两边扩
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # 循环停下时，left 和 right 都多走了一步
            # 真正的回文在 left+1 到 right-1 之间
            return s[left + 1:right]

        for i in range(len(s)):
            odd = expand(i, i)        # 奇数长度：中心是一个字符，如 "bab"
            even = expand(i, i + 1)   # 偶数长度：中心在两个字符之间，如 "bb"
            if len(odd) > len(best):
                best = odd
            if len(even) > len(best):
                best = even

        return best

sol = Solution()
print(sol.longestPalindrome("babad"))  # bab
print(sol.longestPalindrome("cbbd"))   # bb
print(sol.longestPalindrome("a"))      # a
print(sol.longestPalindrome("ac"))     # a