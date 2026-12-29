from collections import Counter


class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        chCnt = Counter(text)
        balloon = Counter("balloon")

        res = len(text)
        for key, value in balloon.items():
            res = min(chCnt[key] // value, res)

        return res
