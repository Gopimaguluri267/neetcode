# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # fast, slow = head, head
        # fp = 0
        # sp = 0
        # slow_prev = None
        # while fast and fast.next:
        #     slow_prev = slow
        #     slow = slow.next
        #     sp += 1
        #     fast = fast.next.next
        #     fp += 2
        
        # l = fp+1 if fast else fp

        # rem_idx = l-n
        # if sp > rem_idx:
        #     start = head
        #     pointer = 0
        # else:
        #     start = slow
        #     pointer = sp
        
        # curr = start
        # prev = slow_prev if pointer else None
        # while curr:
        #     if pointer == rem_idx:
        #         if prev:
        #             prev.next = curr.next
        #             return head
        #         else:
        #             res = curr.next
        #             curr.next = None
        #             return res
        #     else:
        #         prev = curr
        #         curr = curr.next
        #         pointer += 1

        dummy = ListNode(0, head)
        fast, slow = dummy, dummy

        for _ in range(n):
            fast = fast.next
        
        while fast.next:
            slow = slow.next
            fast = fast.next
        
        slow.next = slow.next.next
        return dummy.next

