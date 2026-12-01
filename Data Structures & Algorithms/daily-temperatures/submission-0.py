class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result=[0]*len(temperatures)
        stack=[]
        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0]:
                stackT, stackIndex = stack.pop()
                result[stackIndex]= i- stackIndex
            stack.append((temperatures[i], i))
        return result

#[30,38,,36,35,40,28]
#stack=[(330,0),          ]  [38,34,33,35,40]