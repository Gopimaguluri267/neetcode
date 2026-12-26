# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque
        if not root:
            return []

        res = []
        queue = deque()
        queue.append(root)
        while queue:
            l = []
            next_level_nodes = deque()
            while queue:
                n = queue.popleft()
                l.append(n.val)
                if n.left:
                    next_level_nodes.append(n.left)
                if n.right:
                    next_level_nodes.append(n.right)
            
            res.append(l)
            queue = next_level_nodes

        return res
