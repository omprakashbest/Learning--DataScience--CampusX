"""
-> Missing Number 

Given an array nums containing n distinct numbers in the range[0, n], return the only number in the range that is missing 
from the array.

"""

class Solution:
    def MissingNumber(self, nums: list[int]) -> int:
        n = len(nums) # length of the list 
        sum_nums = n*(n + 1) // 2 # get the Sum of N natural number with formula
        
        # subtract the every val of list with sum_nums and return it.
        for val in nums:
            sum_nums -= val
        return sum_nums
    
obj = Solution()
nums = [9,6,4,2,3,5,7,0,1]
print(obj.MissingNumber(nums))