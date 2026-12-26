"""
->  Maximum Product of two Elements in an Array 

You are given an array of integers nums.

Choose two different indices i and j of that array.

Return the maximum value of (nums[i] - 1) * (nums[j] - 1).

"""

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_val = 0
        curr_val = 0
        
        for val in nums:
            if val > max_val:
                curr_val = max_val
                max_val = val
            elif val > curr_val:
                curr_val = val
        return (max_val - 1) * (curr_val - 1)
                      
            
obj = Solution()
nums = [3, 4, 5, 2]
print(obj.maxProduct(nums))