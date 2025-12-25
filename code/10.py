class Solution:
    def firstUniqChar(self, s: str) -> int:
        alph = 'abcdefghijklmnopqrstuvwxyz'
        a = dict.fromkeys(alph, 0)
        for x in s:
            a[x] += 1
        for x in s:
            if a[x] == 1:
                return s.index(x)
        return -1