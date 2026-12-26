class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = [] #[temperature, index]

        for i,t in enumerate(temperatures):
            while stack and temperatures[i] > stack[-1][0]:
                CurrT,CurrI = stack.pop()
                res[CurrI] = i - CurrI
            stack.append([t,i])
        return res