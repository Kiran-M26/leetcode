class Solution(object):
    def maximizeSum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        m = max(nums)
        ans = 0
        for _ in range(k):
            ans += m
            m += 1
        return ans