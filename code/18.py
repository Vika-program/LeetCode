from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d = {0: 1}
        amount = 0
        count = 0
        for cur in nums:
            amount += cur
            if amount - k in d:
                count += d[amount - k]
            if amount not in d:
                d[amount] = 0
            d[amount] += 1
        return count