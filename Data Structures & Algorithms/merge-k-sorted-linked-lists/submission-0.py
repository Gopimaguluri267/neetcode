# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if len(lists) == 0 or lists == []:
            return None
            
        while len(lists) > 1:
            mergedLists = []

            for l in range(0, len(lists), 2):
                l1 = lists[l]
                l2 = lists[l+1] if (l+1)<len(lists) else None
                mergedLists.append(self.mergeTwoLists(l1, l2))
            lists = mergedLists
        
        return lists[0]
        
    def mergeTwoLists(self, head1, head2):
        d= ListNode()
        dh = d
        while head1 and head2:
            if head1.val <= head2.val:
                d.next = head1
                head1 = head1.next
                d = d.next
            else:
                d.next = head2
                head2 = head2.next
                d = d.next
        
        if head1:
            d.next = head1
        if head2:
            d.next = head2
        
        return dh.next
    
    