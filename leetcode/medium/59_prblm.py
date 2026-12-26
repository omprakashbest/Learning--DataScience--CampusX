"""
-> Count Ways To Build Good Strings 

Given the integers zero, one, low, and high, we can construct a string by starting with an empty string, and then at each step 
perform either of the following:

• Append the character '0' zero times.
• Append the character '1' one times.
• This can be performed any number of times.

A good string is a string constructed by the above process having a length between low and high (inclusive).

Return the number of different good strings that can be constructed satisfying these properties. Since the answer can be large, 
return it modulo 10^9 + 7.

"""

class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        mod = 10**9 + 7
        # Prefixes of the same length have the same number of valid completions.
        dp = {}
        
        def dfs(length):
            # Appending more characters can only increase the length.
            if length > high:
                return 0
            
            if length in dp:
                return dp[length]
            
            # Count stopping here if the current length is valid.
            dp[length] = 1 if length >= low else 0
            
            # Also count both extensions: a block of zeros or a block of ones.
            dp[length] += dfs(length + zero) + dfs(length + one )
            return dp[length] % mod
        
        return dfs(0)  # Start with the empty string.
    
obj = Solution()
low, high, zero, one = 3, 3, 1, 1
print(obj.countGoodStrings(low, high, zero, one))
