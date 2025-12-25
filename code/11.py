from typing import List

class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = []
        nums = sorted(set(nums))
        ind = 0
        n2 = len(nums)
        for i in range(1, n + 1):
            if ind == n2:
                if i > nums[-1]:
                    res.append(i)
            elif nums[ind] != i:
                res.append(i)
            else:
                ind += 1
        return res