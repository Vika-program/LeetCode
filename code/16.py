from typing import List

from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for x in nums:
            d[x] += 1
        a = sorted(d.items(), key=lambda item: item[1], reverse=True)
        print(a)
        return [x[0] for x in a[:k]]