"""
-> Remove Duplicates from Sorted Array 

You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.

You task is to:
    • Modify nums in-place so that its first k elements contain each distinct value exactly once. in sorted order.
    • Return k.

Only the first k elements of nus are checked. The remaining elements can have any value. and you do not need to change the length 
of th array.

"""

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0
        
        k = 1  # Initialize the count of distinct elements
        
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:  # Check for distinct element
                nums[k] = nums[i]  # Place the distinct element at the correct position
                k += 1  # Increment the count of distinct elements
        
        return k  # Return the count of distinct elements
    
obj = Solution()
nums = [0,0,1,1,1,2,2,3,3,4]
print(obj.removeDuplicates(nums))