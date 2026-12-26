class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        #keeping track of current index and height.
        # if curr height smaller than previous, we cannot extend, pop from stack and triangulate the area, use max(area,curr)
        maxArea = 0
        stack = [] # [index, height]

        for i, h in enumerate(heights):
            start = i
            #if curr height greater than last, pop last from stack, compute area.
            while stack and h < stack[-1][1]:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index
            stack.append((start,h))

        for i,h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
            
        return maxArea



