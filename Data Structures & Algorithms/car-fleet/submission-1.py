class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #calculate the time it takes for cars to come, when tailgating a car, it assimilates and becomes one car fleet.

        # time = (target - position) / speed
        # Must be sorted so that its in reverse order starting from the car closest to finish line. 
        pair = [[p,s] for p,s in zip(position,speed)]
        stack = []

        for p,s in sorted(pair,reverse = True):
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)
