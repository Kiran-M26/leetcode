class Solution(object):
    def oddCells(self, m, n, indices):
        """
        :type m: int
        :type n: int
        :type indices: List[List[int]]
        :rtype: int
        """
        mat = []
        for i in range(m):
            temp = [0]*n
            mat.append(temp)
        for i in range(len(indices)):
            for j in range(n):
                mat[indices[i][0]][j] += 1
            for j in range(m):
                mat[j][indices[i][1]] += 1
        ans = 0
        for i in range(m):
            for j in range(n):
                if(mat[i][j]%2 != 0): ans += 1
        return ans