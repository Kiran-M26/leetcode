class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        def c(n, m={}):
            if(n==1): return 1
            if(n==2): return 2
            if n in m: return m[n]
            m[n] = c(n-1)+c(n-2)
            return m[n]
        return c(n)