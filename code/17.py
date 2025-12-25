class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        n = len(nums)
        res = [1] * n
        for i in range(1, n):
            if nums[i] == nums[i - 1] + 1:
                res[i] = res[i - 1] + 1
            elif nums[i] > nums[i - 1] + 1:
                res[i] = 1
            else:
                res[i] = res[i - 1]
        return max(res)