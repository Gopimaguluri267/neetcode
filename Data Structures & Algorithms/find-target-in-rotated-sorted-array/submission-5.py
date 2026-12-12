class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n-1
        res = 0

        while l <= r:
            if nums[l] < nums[r]:
                if nums[l] < nums[res]:
                    res = l
                    break
            
            m = l + ((r-l)//2)
            if nums[m] < nums[res]:
                res = m

            if nums[m] >= nums[l]:
                l = m+1
            else:
                r = m-1
        
        def bin_search(ip, target):
            left = 0
            right = len(ip)-1

            while left<=right:
                mid = left + ((right-left)//2)

                if ip[mid] == target:
                    return mid
                
                elif ip[mid] > target:
                    right = mid-1
                
                else:
                    left = mid+1
            return -1
        
        print(res)
        ans1 = bin_search(nums[res:n], target)
        print(ans1)
        if ans1 == -1:
            ans2 = bin_search(nums[0:res], target)
            print(ans2)
            if ans2 != -1:
                return ans2
        else:
            return ans1+res

        return -1
        