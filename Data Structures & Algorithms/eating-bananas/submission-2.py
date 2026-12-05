import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l=1
        r=max(piles)
        result=r

        while l<=r:
            k= (l+r)//2
            total_duration=0
            for p in piles:
                duration= math.ceil(float(p)/k)
                total_duration+=duration
            if total_duration <=h:
                result=k
                r=k-1
            else:
                l=k+1
        return result
