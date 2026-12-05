"""
-> Longest Common Prefix

Write a function to find the longest common prefix string amongst an array of strings.

if there is no common prefix, return an empty string "".

"""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        
        min_length = min(len(s) for s in strs)
        
        prefix = ""
        
        for i in range(min_length):
            curr_ch = strs[0][i]
            
            if all(s[i] == curr_ch for s in strs):
                prefix += curr_ch
            else:
                break
        return prefix
    
obj = Solution()
strs = ["flower","flow","flight"]
print(obj.longestCommonPrefix(strs))