from typing import List, Counter


class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        numCnt = Counter(nums)

        for _, v in numCnt.items():
            if v % 2:
                return False

        return True
