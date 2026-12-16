class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        currW = 0
        l = 0
        res = k

        for r in range(len(blocks)):
            if blocks[r] == "W":
                currW += 1
            if r - l + 1 == k:
                res = min(res, currW)
                if blocks[l] == "W":
                    currW -= 1
                l += 1

        return res
