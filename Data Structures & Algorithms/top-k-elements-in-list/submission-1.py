class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for num in nums:
            count[num]= count.get(num,0)+1
        arr=[]
        for num in count:
            arr.append((count[num], num))

        heap=[]
        
        for tup in arr:
            heapq.heappush(heap,tup)
            if len(heap) > k:
                heapq.heappop(heap)
        result=[]

        for tup in heap:
            result.append(tup[1])
        return result