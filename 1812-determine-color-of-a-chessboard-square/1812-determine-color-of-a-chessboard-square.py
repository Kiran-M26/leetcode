class Solution(object):
    def squareIsWhite(self, coordinates):
        """
        :type coordinates: str
        :rtype: bool
        """
        r, c = ord(coordinates[0])-96, int(coordinates[1])
        return True if(r%2 == 0 and c%2 == 1) or (r%2 == 1 and c%2 == 0) else False
