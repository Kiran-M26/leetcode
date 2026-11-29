class Solution(object):
    def minTimeToType(self, word):
        """
        :type word: str
        :rtype: int
        """
        ans = len(word)
        alphs = {"a":1,"b":2,"c":3,"d":4,"e":5,"f":6,"g":7,"h":8,"i":9,"j":10,"k":11,"l":12,"m":13,"n":14,"o":15,"p":16,"q":17,"r":18,"s":19,"t":20,"u":21,"v":22,"w":23,"x":24,"y":25,"z":26}
        for i in range(len(word)-1):
            d = abs(alphs[word[i]]-alphs[word[i+1]])
            ans += min(d,abs(d-26))
        d = abs(1-alphs[word[0]])
        dis = min(d, abs(d-26))
        return ans+dis