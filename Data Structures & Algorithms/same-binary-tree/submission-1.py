# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (not p) and (not q):
            return True
        if (not p) or (not q):
            return False
        
        # stack1 = [[p, 'root']]
        # stack2 = [[q, 'root']]
        # while stack1 and stack2:
        #     node1, pos1 = stack1.pop()
        #     node2, pos2 = stack2.pop()
        #     if node1.val != node2.val or pos1 != pos2:
        #         return False
        #     if node1.left: stack1.append([node1.left, 'left'])
        #     if node1.right: stack1.append([node1.right, 'right'])
        #     if node2.left: stack2.append([node2.left, 'left'])
        #     if node2.right: stack2.append([node2.right, 'right'])
        
        # if stack1 or stack2:
        #     return False

        stack = [[p, q]]
        while stack:
            n1, n2 = stack.pop()
            if (not n1) and (not n2):
                continue
            if (not n1) or (not n2) or (n1.val != n2.val):
                return False
            stack.append([n1.left, n2.left])
            stack.append([n1.right, n2.right])
        
        return True