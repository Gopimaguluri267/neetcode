"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if not head:
            return None
        
        node_to_copy = {}
        curr = head
        while curr:
            node_to_copy[curr] = Node(curr.val)
            curr = curr.next
        
        c = head
        while c:
            node_to_copy[c].next = node_to_copy[c.next] if c.next else None
            node_to_copy[c].random = node_to_copy[c.random] if c.random else None
            c = c.next
        
        return node_to_copy[head]

        
