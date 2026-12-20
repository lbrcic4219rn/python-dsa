from typing import List


class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        def isPali(s: str) -> bool:
            l, r = 0, len(s) - 1
            while l <= r:
                if s[l] != s[r]:
                    return False
                r -= 1
                l += 1
            return True

        for word in words:
            if isPali(word):
                return word

        return ""
