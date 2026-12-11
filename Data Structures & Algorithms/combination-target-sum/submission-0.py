class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result=[]
        path=[]
        
        def go(start, remaining):
            if remaining == 0:
                result.append(path[:])
                return
            
            for i in range(start, len(nums)):
                if nums[i] > remaining:
                    continue
                path.append(nums[i])
                go(i, remaining-nums[i])
                path.pop()
            

        go(0,target)
        return result