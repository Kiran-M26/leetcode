class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        a = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        ans = []
        for i in range(len(s)):
            if(i%2 == 0): ans.append(s[i])
            else:
                ind = 0
                for j in range(26):
                    if(a[j] == s[i-1]):
                        ind = j
                        break
                ans.append(a[ind+int(s[i])])
        return "".join(ans)