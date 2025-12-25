from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = nums[:]
        for i in range(1, len(n)):
            if n[i] == n[i - 1]:
                nums.remove(n[i-1])