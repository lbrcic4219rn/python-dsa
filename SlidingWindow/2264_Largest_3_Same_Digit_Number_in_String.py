class Solution:
    def largestGoodInteger(self, num: str) -> str:
        l = 0
        res = ""
        for r in range(len(num)):
            if r - l == 2:
                if num[r] == num[r - 1] == num[r - 2]:
                    res = max(res, num[l: r + 1])
                l += 1
        return res
