class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()

        def compute_time(piles, k):
            total_time = 0
            for i in piles:
                if i/k == i//k:
                    total_time += (i//k)
                else:
                    total_time += ((i//k)+1)
            return total_time
        
        n = len(piles)
        l = 1
        r = max(piles)
        best_rate = float("inf")

        while l<=r:
            k = l + ((r-l)//2)
            # if compute_time(piles, k) == h:
            #     return k
            if compute_time(piles, k) <= h:
                best_rate = min(best_rate, k)
                r = k-1
            else:
                l = k+1
        
        return best_rate
            

