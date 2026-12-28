"""
-> Squares of a Sorted Array

Given an integer array nums sorted in non-decreasing order, return an array of squares of each number sorted in non-decreasing 
order.

"""

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        res = []
        
        for val in nums:
            res.append(int(val**2))
        res.sort()
        return res
    
obj = Solution()
nums = [-4, -1, 0, 3, 10]
print(obj.sortedSquares(nums))