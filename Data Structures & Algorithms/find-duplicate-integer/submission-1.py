class ListNode:
    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        fast, slow = 0, 0
        while nums[fast] and nums[nums[fast]]:
            fast = nums[nums[fast]]
            slow = nums[slow]
            if fast == slow:
                break
        
        print(slow)
        slow2 = 0
        while nums[slow] and nums[slow2]:
            if slow == slow2:
                return slow
            slow = nums[slow]
            slow2 = nums[slow2]
