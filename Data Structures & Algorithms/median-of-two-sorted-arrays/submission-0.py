class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(B) < len(A):
            A, B = B, A
        n1 = len(A)
        n2 = len(B)
        total = n1+n2
        half = total//2
        l = 0
        r = n1-1

        while True:
            m = l + ((r-l)//2)
            j = half-m-2

            Aleft = A[m] if m>=0 else float("-inf")
            Aright = A[m+1] if m+1 < n1 else float("inf")

            Bleft = B[j] if j>=0 else float("-inf")
            Bright = B[j+1] if j+1 < n2 else float("inf")

            if Aleft <= Bright and Aright >= Bleft:
                if total % 2 == 0:
                    return (max(Aleft, Bleft) + min(Aright, Bright))/2
                else:
                    return min(Aright, Bright)
            
            elif Aright < Bleft:
                l = m+1
            
            else:
                r = m-1
        