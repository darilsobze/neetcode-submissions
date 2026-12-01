class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_volume=0
        left=0
        right=len(heights)-1
        while left<right:
            curr_volume= min(heights[left], heights[right]) * (right-left)
            max_volume= max(max_volume, curr_volume)
            if heights[right] > heights[left]:
                left+=1
            else:
                right-=1
        return max_volume