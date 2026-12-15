# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = head
        slow = head

        while fast and slow:

            try:
                fast = fast.next.next
            except:
                fast = None
            try:
                slow = slow.next
            except:
                slow = None

            if fast and slow and fast.val == slow.val:
                return True
        
        return False