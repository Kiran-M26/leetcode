class Solution(object):
    def checkGoodInteger(self, n):
        """
        :type n: int
        :rtype: bool
        """
        ss, ds = 0, 0
        while(n>0):
            ld = n%10
            ss += ld*ld
            ds += ld
            n //= 10
        return (ss-ds) >= 50