from typing import List


class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        for i in range(1, len(nums)):
            if nums[i - 1] == nums[i]:
                nums[i - 1] += nums[i]
                nums[i] = 0
        indx = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                continue
            nums[indx] = nums[i]
            indx += 1

        for i in range(indx, len(nums)):
            nums[i] = 0

        return nums
