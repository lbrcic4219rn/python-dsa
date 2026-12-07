from collections import Counter


class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = Counter(s)
        odd = False
        res = 0
        for _, ct in counts.items():
            if ct % 2:
                res += ct - 1
                odd = True
            else:
                res += ct
        return res + odd
