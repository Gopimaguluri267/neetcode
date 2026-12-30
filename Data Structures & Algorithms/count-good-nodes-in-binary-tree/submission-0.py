# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        stack = [(root, root.val)]

        while stack:
            node, path_max = stack.pop()
            if node.val >= path_max:
                count += 1
            
            if node.left:
                stack.append((node.left, max(path_max, node.left.val)))
            if node.right:
                stack.append((node.right, max(path_max, node.right.val)))
        
        return count