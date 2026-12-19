class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        st = ""
        for i in words:
            st += i
            if(st == s): return True
        return False