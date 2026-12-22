class Solution:
    def trap(self, height: List[int]) -> int:
        # Area = height * width
        # 0 in height = at least a block of water.

        # Check if the next number in list is 0.
        # if 0, then store, num_max(height) * 1 blocks of water

        # We could do it one column by a time

        # blocks are basically just now(highest) - next * 1 volume
        # must end with a close.

        l, r = 0,len(height)-1
        l_max, r_max = height[l],height[r]
        total = 0

        #S1
        if not height: return 0

        while l < r:
            if l_max < r_max:
                l+=1
                l_max = max(l_max,height[l])
                total += l_max - height[l]
            else:
                r-=1
                r_max = max(r_max,height[r])
                total += r_max - height[r]


        return total





        #S2
        # while l < r:
        #     if height[l] <= height[r]:
        #         if l_max - height[l] > 0:
        #             total += l_max - height[l]
        #         else:
        #             l_max = max(height[l],l_max)
        #         l += 1
                
        #     else:
        #         if r_max - height[r] > 0:
        #             total += r_max - height[r]
        #         else:
        #             r_max = max(height[r],r_max)
        #         r -= 1
            
        
        # return total



