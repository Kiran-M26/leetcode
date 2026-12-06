class Solution(object):
    def countOppositeParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ans = [0]*len(nums)
        e, o = 0, 0
        for i in range(len(nums)-1, -1, -1):
            if(nums[i]%2 == 0):
                e += 1
                ans[i] = o
            else:
                o += 1
                ans[i] = e
        return ans