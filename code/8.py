from typing import List

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        d1 = {}
        d2 = {}
        res = []
        for x in nums1:
            if x in d1:
                d1[x] += 1
            else:
                d1[x] = 1
        for x in nums2:
            if x in d2:
                d2[x] += 1
            else:
                d2[x] = 1
        for x in nums2:
            if x in d1 and min(d1[x], d2[x]) >= 1 and x not in res:
                for i in range(min(d1[x], d2[x])):
                    res.append(x)
        return res