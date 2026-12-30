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
            res.append(queue[-1].val)
            curr_level_len = len(queue)
            for _ in range(curr_level_len):
                n = queue.popleft()
                # right_most_node_val = n.val
                if n.left:
                    queue.append(n.left)
                if n.right:
                    queue.append(n.right)
            # if right_most_node_val is not None: res.append(right_most_node_val)
        
        return res
