"""
-> Spiral Matrix Ⅱ 

Given a positive integer n, generate an n x n matrix filled with elements from 1 to n^2 in spiral order.

"""

class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        # Give each row its own list so updates don't affect other rows.
        matrix = [[0]* n for _ in range(n)]
        
        # These four boundaries mark the edges of the unfilled square.
        left, right = 0, n - 1
        top, bottom = 0, n - 1
        val = 1
        
        # Fill one layer clockwise, moving each edge inward once it's filled.
        while left <= right:
            # Move right across the top row.
            for col in range(left, right + 1):
                matrix[top][col] = val
                val += 1
            top += 1
        
            # Move down the right column, skipping the filled top corner.
            for row in range(top, bottom + 1):
                matrix[row][right] = val 
                val += 1
            right -= 1
            
            # Move left across the bottom row.
            for col in range(right, left - 1, -1):
                matrix[bottom][col] = val
                val += 1
            bottom -= 1
            
            # Move up the left column, skipping both filled corners.
            for row in range(bottom, top - 1, -1):
                matrix[row][left] = val
                val += 1
            left += 1
        return matrix

obj = Solution()
n = 3
print(obj.generateMatrix(n))
