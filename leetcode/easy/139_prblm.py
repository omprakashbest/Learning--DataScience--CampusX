"""
-> Length of Last Word 

Given a string s consisting of words, and spaces, return the length of the last word in the string.

A word is a maximal substring consisting of non-space character only.

"""

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        return len(s.split()[-1]) # split the string into words and return the length of the last word 

obj = Solution()
s = "   fly me   to   the moon  "
print(obj.lengthOfLastWord(s))
