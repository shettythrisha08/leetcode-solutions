class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars=sorted(list(zip(position,speed)),reverse=True)

        arrival_time=[]

        for pos,spd in cars:
            arrival_time.append((target-pos)/spd)

        stack=[]

        for i in range(len(arrival_time)):
            if not stack or arrival_time[i]>stack[-1]:
                stack.append(arrival_time[i])


        return len(stack)
