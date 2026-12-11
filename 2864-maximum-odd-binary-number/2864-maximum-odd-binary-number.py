class Solution(object):
    def maximumOddBinaryNumber(self, s):
        """
        :type s: str
        :rtype: str
        """
        ans = ["0"]*len(s)
        cnt = 0
        for i in s:
            if(i == "1"): cnt += 1
        
        for i in range(cnt-1):
            ans[i] = "1"
        ans[len(s)-1] = "1"
        return "".join(ans)