"""
-> Largest Positive Integer that Exists With Its Negative 

Given an integer array nums that does not contain any zeros, find the larges positive integer k such that both k and -k exist in the 
array.

Return the positive integer k, if there is no such integer, return -1.

"""

class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        nums.sort()
        
        res = -1
        i = 0
        j = len(nums) - 1
        
        while i < j:
            if nums[i] + nums[j] == 0:
                res = max(res, nums[j])
                i += 1
                j -= 1
            elif nums[i] + nums[j] < 0:
                i += 1
            else:
                j -= 1
        return res
    
obj = Solution()
nums = [-10, 8, 6, 7, -2, -3]
print(obj.findMaxK(nums))