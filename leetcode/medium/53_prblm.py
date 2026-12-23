"""
-> Longest Palindromic Subsequence 

Given a string s, find the longest palindromic subsequence's length in s.

A subsequence is a sequence that can be derived from another sequence by deleting some or no elements without changing the order 
of the remaining elements.

"""

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        # Store the longest palindromic subsequence length for each inclusive range (l, r).
        cache = {}

        def dfs(l, r):
            # Base case 1: No characters remaining
            if l > r:
                return 0

            # Base case 2: One character remaining
            if l == r:
                return 1

            # Reuse the result if another recursive call already solved this range.
            if (l, r) in cache:
                return cache[(l, r)]

            if s[l] == s[r]:
                # Matching ends add two characters to the best palindrome inside.
                cache[(l, r)] = 2 + dfs(l + 1, r - 1)
            else:
                # The ends cannot both be used. Try skipping each one and keep the longer result.
                cache[(l, r)] = max(
                    dfs(l + 1, r),
                    dfs(l, r - 1)
                )

            return cache[(l, r)]

        # Start with the entire string.
        return dfs(0, len(s) - 1)
    
# Example usage
obj = Solution()
s = "bbbab"
print(obj.longestPalindromeSubseq(s)) 
