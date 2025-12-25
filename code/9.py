class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alph = 'zyxwvutsrqponmlkjihgfedcba'
        a = dict.fromkeys(alph, 0)
        b = dict.fromkeys(alph, 0)
        for x in s:
            a[x] += 1
        for x in t:
            b[x] += 1
        return a == b