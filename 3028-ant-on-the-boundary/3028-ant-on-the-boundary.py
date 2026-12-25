class Solution(object):
    def returnToBoundaryCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cnt = 0
        cp = 0
        for i in nums:
            cp += i
            if(cp == 0): cnt += 1
        return cnt