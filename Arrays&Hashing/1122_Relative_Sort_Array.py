from typing import List, Counter


class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        arr1.sort()
        counts = Counter(arr1)
        arr2Set = set(arr2)
        res = []

        for num in arr2:
            res += [num] * counts[num]

        for num, cnt in counts.items():
            if num not in arr2Set:
                res += [num] * cnt
        return res
