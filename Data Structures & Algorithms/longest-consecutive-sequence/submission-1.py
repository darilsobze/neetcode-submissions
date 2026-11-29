class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums_set= set(nums)
        max_length=1
        
        for num in nums_set:
            length=1
            if num-1 in nums_set:
                continue
            while num+1 in nums_set:
                length+=1
                num+=1
            max_length= max(max_length, length)
        return max_length