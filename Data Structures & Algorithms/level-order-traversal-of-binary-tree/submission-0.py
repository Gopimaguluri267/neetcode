# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []
        queue = [root]
        while queue:
            # node = queue.pop(0)
            next_level_nodes = []
            l = []
            while queue:
                n = queue.pop(0)
                l.append(n.val)
                if n.left:
                    next_level_nodes.append(n.left)
                if n.right:
                    next_level_nodes.append(n.right)
            
            res.append(l)
            queue = next_level_nodes

        return res
