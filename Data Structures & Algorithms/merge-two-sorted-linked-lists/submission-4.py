# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr1, curr2 = list1, list2

        if not list1 and not list2:
            return list1
        if not list1:
            return list2
        if not list2:
            return list1

        dummy = ListNode()
        res = ListNode(val=float("inf"))
        
        while curr1 and curr2:
            print(res.val)
            # nxt1, nxt2 = curr1.next, curr2.next

            if curr1.val <= curr2.val:
                if curr1.val < res.val:
                    res = curr1
                dummy.next = curr1
                dummy = curr1
                curr1 = curr1.next
                # curr1.next = curr2
                # if prev:
                #     prev.next = curr1
                # prev = curr2
            else:
                if curr2.val < res.val:
                    res = curr2
                dummy.next = curr2
                dummy = curr2
                curr2 = curr2.next
                # curr2.next = curr1
                # if prev:
                #     prev.next = curr2
                # prev = curr1
            
            # curr1, curr2 = nxt1, nxt2

        if curr1:
            dummy.next=curr1
        if curr2:
            dummy.next=curr2

        
        return res
