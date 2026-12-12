from typing import List


class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        if m * n != len(original):
            return []

        res = []
        indx = 0
        for i in range(m):
            curr = []
            for j in range(n):
                curr.append(original[indx])
                indx += 1
            res.append(curr)

        return res
