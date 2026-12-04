class Solution(object):
    def scoreValidator(self, events):
        """
        :type events: List[str]
        :rtype: List[int]
        """
        s, c = 0, 0
        for i in events:
            if(c == 10): break
            elif i in "0123456": s += int(i)
            elif(i == "W"): c += 1
            else: s += 1
        return [s, c]