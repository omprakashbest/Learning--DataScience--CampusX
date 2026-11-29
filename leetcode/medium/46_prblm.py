"""
-> Generate Parentheses

Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

"""

class Solution:
    def generateParentheses(self, n: int) -> list[int]:
        stack = []
        res = []
        
        def backtrack(open, close):
            if open == close == n:
                res.append("".join(stack))
                return
            
            if open < n:
                stack.append("(")
                backtrack(open + 1, close)
                stack.pop()
            
            if close < open:
                stack.append(")")
                backtrack(open, close + 1)
                stack.pop()
        
        backtrack(0, 0)
        return res

obj = Solution()
n = 3
print(obj.generateParentheses(n))
