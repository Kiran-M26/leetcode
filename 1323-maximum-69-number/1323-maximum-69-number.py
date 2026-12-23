class Solution(object):
    def maximum69Number (self, num):
        """
        :type num: int
        :rtype: int
        """
        n = []
        while(num>0):
            n.append(num%10)
            num//=10
        
        n.reverse()
        for i in range(len(n)):
            if(n[i] == 6): 
                n[i] = 9
                break
        ans = 0
        for i in n:
            ans = ans*10 + i
        return ans