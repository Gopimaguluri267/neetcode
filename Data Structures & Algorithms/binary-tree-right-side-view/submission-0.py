# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        if not root:
            return []
        
        from collections import deque
        queue = deque()
        queue.append(root)
        res = []

        while queue:
            next_level_nodes = deque()
            curr_vals = []
            while queue:
                n = queue.popleft()
                curr_vals.append(n.val)
                if n.left:
                    next_level_nodes.append(n.left)
                if n.right:
                    next_level_nodes.append(n.right)
            
            queue = next_level_nodes
            res.append(curr_vals[-1])
        
        return res
