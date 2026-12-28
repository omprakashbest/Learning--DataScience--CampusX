"""
-> Count Elements With MAximum Frequency 

You are given an array nums consisting of positive integers.

Return the total frequencies of elements in nums such that those elements all have the maximum frequency.

The frequency of an element is the number of occurrences of that element in the array.

"""

from collections import Counter

class Solution:
    def maxFrequencyElements(self, nums: list[int]) -> int:
        frequencies = Counter(nums)
        max_frequency = max(frequencies.values())

        res = 0

        for count in frequencies.values():
            if count == max_frequency:
                res += count

        return res
    
obj = Solution()
nums = [1,2,2,3,1,4]
print(obj.maxFrequencyElements(nums))
