class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
    # for every interation, find target - nums[i] in seen
    # hash table, O(1)

    #brute force: iterate through each element, nested for-loop.

    #O(1) = no extra memory.

    #store both the index and value. 
#        seen = {}

#        for i, n in enumerate(numbers):
#            want = target - n
#
#            if want in seen and seen[want] < i:
#               return [seen[want]+1,i+1]
#
#            seen[n] = i

    
        l , r = 0, len(numbers) - 1

        while l < r:
            if numbers[l] + numbers[r] == target:
                return [l+1,r+1]
            elif numbers[l] + numbers[r] > target and l < r:
                r -= 1
            else:
                l += 1
            
        

        
        



