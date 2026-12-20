class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        m = max(nums)
        ans = 0
        for i in nums:
            ans += (m-i)
        return ans