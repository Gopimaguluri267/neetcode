# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        new = ListNode()
        dummy = new
        curr1, curr2 = l1, l2
        quot = 0

        while curr1 or curr2 or quot:
            s = quot
            if curr1:
                s += curr1.val
            if curr2:
                s += curr2.val
            quot = s//10
            # if quot>0:
            rem = s%10
            dummy.next = ListNode(val=rem)
            # else:
            #     rem = 0
            #     dummy.next = ListNode(val=s)
            dummy = dummy.next
            curr1 = curr1.next if curr1 else None
            curr2 = curr2.next if curr2 else None
        
        # if curr1:
        #     l = curr1
        # elif curr2:
        #     l = curr2
        # else:
        #     l = None
        
        # while l:
        #     s = l.val + quot if quot else l.val
        #     quot = s//10
        #     if quot>0:
        #         rem = s%10
        #         dummy.next = ListNode(val=rem)
        #     else:
        #         rem = 0
        #         dummy.next = ListNode(val=s)
        #     dummy = dummy.next
        #     l = l.next

        # if quot:
        #     dummy.next = ListNode(val=quot)
        
        return new.next

