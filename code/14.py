from typing import  List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        for i in strs:
            key = "".join(sorted(i))
            if key in hashMap:
                hashMap[key].append(i)
            else:
                hashMap[key] = [i]
        return list(hashMap.values())