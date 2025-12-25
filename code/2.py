from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        x = nums[:]
        for i in range(len(x)):
            if x[i] == val:
                nums.remove(val)