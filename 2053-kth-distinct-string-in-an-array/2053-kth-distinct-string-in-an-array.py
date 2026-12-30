class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        a = {}
        for i in arr:
            if i in a: a[i] += 1
            else: a[i] = 1
        for i in arr:
            if(a[i] == 1): 
                if(k == 1): return i
                k -= 1
        return ""