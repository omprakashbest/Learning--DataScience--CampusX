"""
-> Validate Stack Sequences 

Given two integer arrays pushed and popped each with distinct values, return true if this could have been the result of a sequence of 
push and pop operations on an initially empty stack, or false otherwise.

"""

class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        stack = []
        i = 0
        
        for n in pushed:
            stack.append(n)
            while stack and i < len(popped) and popped[i] == stack[-1]:
                stack.pop()
                i += 1
        return not stack

obj = Solution()
pushed = [1,2,3,4,5]
popped = [4,5,3,2,1]
print(obj.validateStackSequences(pushed, popped)) 