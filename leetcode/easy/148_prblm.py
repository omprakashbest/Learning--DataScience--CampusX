"""
-> Sum of Left Leaves 

Given the root of a binary tree, return the sum of all left leaves.
A leaf is a node with no children. A left leaf is a leaf that is the left child of another node.

"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val 
        self.left = left
        self.right = right
        
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        
        def dfs( curr, parent):
            if not curr:
                return 0
            
            if not curr.left and not curr.right:
                if parent and parent.left == curr:
                    return curr.val
                return 0

            left = dfs(curr.left, curr)
            right = dfs(curr.right, curr)
            
            return left + right
        
        return dfs(root, None)
        