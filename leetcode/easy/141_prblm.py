""" 
-> Special Positions in a Binary Matrix

Given an m x n binary matrix mat, return the number of special position in mat.

A position (i, j) is called special if mat[i][j] == 1 and all other element is row i and column j are 0 (rows and columns are 
0-indexed).

"""

class Solution:
    def numSpecial(self, mat: list[list[int]]) -> int:
        res = 0

        n = len(mat)
        m = len(mat[0])

        rowCount = [0] * n
        colCount = [0] * m

        # Step 1: Count 1s in each row and column
        for r in range(n):
            for c in range(m):
                if mat[r][c] == 1:
                    rowCount[r] += 1
                    colCount[c] += 1

        # Step 2: Find special positions
        for r in range(n):
            for c in range(m):
                if (mat[r][c] == 1 and
                    rowCount[r] == 1 and
                    colCount[c] == 1):
                    res += 1

        return res


obj = Solution()
matrix = [[1, 0, 0], [0, 0, 1], [1, 0, 0]]
print(obj.numSpecial(matrix))
        
    
obj = Solution()
matrix = [[1,0,0],[0,0,1],[1,0,0]]
print(obj.numSpecial(matrix))