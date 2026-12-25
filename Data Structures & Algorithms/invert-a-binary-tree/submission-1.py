# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root or root == []:
            return None
        
        # ITERATIVE
    #     stack = [root]
    #     while stack:
    #         node = stack.pop()
    #         if node.right: stack.append(node.right)
    #         if node.left: stack.append(node.left)
    #         self.invertNode(node)
        
    #     return root

    # def invertNode(self, node):
    #     left = node.left
    #     node.left = node.right
    #     node.right = left

        # RECURSIVE
        root.left, root.right = root.right, root.left
        if root.left: self.invertTree(root.left)
        if root.right: self.invertTree(root.right)

        return root
