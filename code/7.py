class Solution:
    def isHappy(self, n: int) -> bool:
        while n != 1 and n > 9:
            s = 0
            n = str(n)
            for i in range(len(n)):
                s += int(n[i]) ** 2
            n = s
        return n == 1 or n == 7