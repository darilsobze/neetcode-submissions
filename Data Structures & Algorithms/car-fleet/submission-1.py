class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:    
        pos_with_speed=[]
        for i in range(len(position)):
            pos_with_speed.append((position[i],speed[i]))
        pos_with_speed.sort(reverse=True)

        fleet=0
        ahead_time=[]
        for pos, spd in pos_with_speed:
            rest_time= (target-pos)/spd
            ahead_time.append(rest_time)

            if len(ahead_time)>=2 and ahead_time[-1]<= ahead_time[-2]:
                ahead_time.pop()

        return len(ahead_time)
        
        #target = 10, position = [4,1,0,7], speed = [2,2,1,1,] 
        #pos_with_speed=[(7,1),(4,2),(1,2),(0,1)]
        #stack=[3,]
        #fleet =1