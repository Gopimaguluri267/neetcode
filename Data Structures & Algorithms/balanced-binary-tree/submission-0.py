# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        return True if self.maxDepth(root) else False
        
    
    def maxDepth(self, node):
        if not node:
            return 0
        
        left_height = self.maxDepth(node.left)
        right_height = self.maxDepth(node.right)
        if left_height is False or right_height is False:
            return False
        if abs(left_height - right_height) > 1:
            return False
        return 1+max(left_height, right_height)