from typing import List

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = []
        res.append([1])
        for _ in range(1, numRows):
            l = len(res[-1]) + 1
            a = [0] * l
            a[0] = 1
            a[-1] = 1
            for i in range(1, l - 1):
                a[i] = res[-1][i - 1] + res[-1][i]
            res.append(a)
        return res