class Solution(object):
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = set(nums)
        for i in n:
            r = 0
            temp = i
            while(i>0):
                r = r*10 + i%10
                i //= 10
            if r not in n: return temp
        return -1