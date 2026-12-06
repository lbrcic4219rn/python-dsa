from typing import List


class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        l, r = 0, len(nums) - 1
        indx = len(nums) - 1
        while l <= r:
            if abs(nums[l]) > abs(nums[r]):
                res[indx] = nums[l] * nums[l]
                l += 1
            else:
                res[indx] = nums[r] * nums[r]
                r -= 1
            indx -= 1

        return res
