class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for num in nums:
            count[num]= count.get(num,0)+1
        arr=[]
        for num in count:
            arr.append((count[num], num))
        arr.sort()
        result=[]
        while k>0:
            result.append(arr.pop()[1])
            k-=1
        return result
        