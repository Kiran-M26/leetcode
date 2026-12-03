class Solution(object):
    def generateKey(self, num1, num2, num3):
        """
        :type num1: int
        :type num2: int
        :type num3: int
        :rtype: int
        """
        ans = []
        
        for i in  range(4):
            m1, m2, m3 = num1%10, num2%10, num3%10
            ans.append(min(m1, m2, m3))
            num1 //= 10
            num2 //= 10
            num3 //= 10
        ans[0], ans[3] = ans[3], ans[0]
        ans[1], ans[2] = ans[2], ans[1]
        r = 0
        for i in range(4):
            r = (r*10)+ans[i]
        return r