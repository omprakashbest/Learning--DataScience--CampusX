"""
-> Divide Array Into Arrays With Max Difference 

You are given an integer array nums of size n where n is a multiple of 3 and a positive integer k.

Divide the array nums into n / 3 arrays of size 3 satisfying the following condition:

    • The difference between any two elements in one array is less than or equal to k.
    
Return a 2D array containing the arrays. If it is impossible to satisfy te conditions, return an empty array. And if there are multiple 
answer. Return any of them.

"""

class Solution:
    def divideArray(self, nums: list[int], k: int) -> list[list[int]]:
        # Sort so each smallest remaining number is grouped with its two closest neighbors.
        nums.sort()
        res = []
        
        for i in range(0, len(nums), 3):
            # The largest difference in a sorted triple is between its first and last values.
            if nums[i + 2] - nums[i] > k:
                return []
            # add the element in res list 
            res.append([nums[i], nums[i+1], nums[i + 2]])
        return res
    
obj = Solution()
nums, k = [1, 3, 4, 8, 7, 9, 3, 5, 1], 2 
print(obj.divideArray(nums, k))
