"""
-> Find the Index of the first Occurrence in a String

Given two strings needle and haystack, return the index of the first occurrence of needle in haystack, or -1 if needle 
is not part of haystack.

"""


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle == "":
            return 0
        
        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i:i + len(needle)] == needle:
                return i
        return -1
    
obj = Solution()
haystack = "sadbutsad"
needle = "sad"
print(obj.strStr(haystack, needle))