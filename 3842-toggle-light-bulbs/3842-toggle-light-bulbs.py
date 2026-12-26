class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        freq = {}
        for i in bulbs:
            if i in freq: freq[i] += 1
            else: freq[i] = 1
        ans = []
        for k, v in freq.items():
            if(v%2 != 0): ans.append(k)
        ans.sort()
        return ans