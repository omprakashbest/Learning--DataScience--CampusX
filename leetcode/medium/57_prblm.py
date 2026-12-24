"""
-> Uncrossed Lines

You are given two integer arrays nums1 and nums2. We write the integers of nums1 and nums2 (in the order they are given) on two 
separate horizontal lines.

We may draw connecting lines: a straight line connecting two numbers nums1[i] and nums2[j] such that:

• nums1[i] == nums2[j], and
• the line we draw does not intersect any other connecting (non-horizontal) line.

Note that a connecting line cannot intersect even at the endpoints (i.e., each number can only belong to one connecting line).

Return the maximum number of connecting lines we can draw int this way.

"""

class Solution:
    def maxUncrossedLines(self, nums1: list[int], nums2: list[int]) -> int:
        
        def dfs(i, j):
            if i == len(nums1) or j == len(nums2):
                return 0

            if (i, j) in dp:
                return dp[(i, j)]
            
            if nums1[i] == nums2[j]:
                dp[(i, j)] = 1 + dfs(i + 1, j + 1)
            else:
                dp[(i, j)] = max(dfs(i + 1, j), dfs(i, j + 1))
            
            return dp[(i, j)]
        
        dp = {}
        return dfs(0, 0)


obj = Solution()
nums1, nums2 = [1,4,2], [1,2,4]
print(obj.maxUncrossedLines(nums1, nums2))
