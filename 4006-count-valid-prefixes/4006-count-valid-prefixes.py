class Solution(object):
    def countValidPrefixes(self, s):
        """
        :type s: str
        :rtype: int
        """
        o, z = 0, 0
        ans =  0
        for i in s:
            if(i == "1"): o += 1
            else: z += 1
            if((o == z-1) or (z == o-1) or (o == z)): ans += 1
        return ans