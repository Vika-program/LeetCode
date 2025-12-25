from typing import List

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        d = {}
        for i, val in enumerate(nums):
            if val in d and abs(i - d[val]) <= k:
                return True
            else:
                d[val] = i
        return False