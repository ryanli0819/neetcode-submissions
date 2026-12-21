class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #pointer problem
        # A: min(start,end) * end[i] - start[i]
        # fnl = 0

        
        # for l in range(len(heights)):
        #     for r in range(l+1,len(heights)):
        #         curr_area = min(heights[l],heights[r]) * (r - l)
        #         fnl = max(fnl,curr_area)

        # return fnl

        fnl = 0
        l, r = 0, len(heights)-1

        while l < r:
            curr_area = min(heights[l],heights[r]) * (r - l)
            fnl = max(fnl,curr_area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return fnl