class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #res = [temperature, index]
        res = [0] * len(temperatures)
        stack = []

        # we want to keep track of curr val and its appeared index

        for i,t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                currT, curr_index = stack.pop()
                res[curr_index] = i - curr_index
            stack.append([t,i])
        
        return res
            

