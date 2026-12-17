# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if head.next is None:
            return
        
        fast, slow = head, head
        p = None
        while fast and fast.next:
            p = slow
            fast = fast.next.next
            slow = slow.next
        head2 = slow
        if p:
            p.next = None

        curr = head2
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        head2 = prev

        dummy = ListNode()
        curr1, curr2 = head, head2
        while curr1 and curr2:
            dummy.next = curr1
            nxt1 = curr1.next
            dummy.next.next = curr2
            dummy = dummy.next.next
            nxt2 = curr2.next
            curr1, curr2 = nxt1, nxt2

        if curr1:
            dummy.next = curr1
        if curr2:
            dummy.next = curr2
                
        return

