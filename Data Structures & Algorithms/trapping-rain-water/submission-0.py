class Solution:
    def trap(self, height: List[int]) -> int:
        # Area = height * width
        # 0 in height = at least a block of water.

        # Check if the next number in list is 0.
        # if 0, then store, num_max(height) * 1 blocks of water

        # We could do it one column by a time

        # blocks are basically just now(highest) - next * 1 volume
        # must end with a close.
        l, l_max, r, r_max = 0, 0,len(height)-1, height[len(height)-1]
        total = 0
        while l < r:
            if height[l] <= height[r]:
                if l_max - height[l] > 0:
                    total += l_max - height[l]
                else:
                    l_max = max(height[l],l_max)
                l += 1
                
            else:
                if r_max - height[r] > 0:
                    total += r_max - height[r]
                else:
                    r_max = max(height[r],r_max)
                r -= 1
            
                
            
        
        return total