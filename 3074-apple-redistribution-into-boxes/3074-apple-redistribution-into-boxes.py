class Solution(object):
    def minimumBoxes(self, apple, capacity):
        """
        :type apple: List[int]
        :type capacity: List[int]
        :rtype: int
        """
        a = sum(apple)
        ans = 0
        capacity.sort(reverse = True)
        for i in range(len(capacity)):
            if(a<=0): 
                ans = i
                break
            a -= capacity[i]
        return ans if(ans > 0) else len(capacity)