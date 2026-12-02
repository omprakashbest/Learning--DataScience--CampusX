"""
-> Search Insert Position 

Given a sorted array of distinct integers and a target value, return the index if the target is found. if not, return the index
where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

"""

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        
        while l <= r:
            mid = (l + r) // 2
            
            if nums[mid] > target:
                r = mid - 1
            elif nums[mid] < target:
                l = mid + 1
            elif nums[mid] == target:
                return mid
        return l
    
obj = Solution()
nums = [1, 3, 5, 7]
target = 5
print(obj.searchInsert(nums, target))