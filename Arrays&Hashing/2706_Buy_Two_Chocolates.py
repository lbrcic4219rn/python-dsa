from typing import List


class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        min1 = min2 = max(prices)

        for p in prices:
            if p < min1:
                min2 = min1
                min1 = p
                continue
            if p < min2:
                min2 = p

        return money - min1 - min2 if money - min1 - min2 >= 0 else money
