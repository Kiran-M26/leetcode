import math
class Solution(object):
    def totalMoney(self, n):
        """
        :type n: int
        :rtype: int
        """
        ans = 0
        weeks = n//7
        rem = n%7
        s = 1
        for i in range(weeks):
            for j in range(7):
                ans += (j+s)
            s += 1
        for i in range(rem): ans += (s+i)
        return ans
            