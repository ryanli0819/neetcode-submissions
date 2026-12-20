class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
    # for every interation, find target - nums[i] in seen
    # hash table, O(1)

    #brute force: iterate through each element, nested for-loop.

    #O(1) = no extra memory.

    #store both the index and value. 
        seen = {}

        for i, n in enumerate(numbers):
            want = target - n

            if want in seen and seen[want] < i:
                return [seen[want]+1,i+1]

            seen[n] = i

    
    # two pointers
    #l , r = 0, len(numbers) - 1

    #while l < r:
        #while numbers[i] + numbers[j] != target and i < j:
            #i += 1
        
        #return [i,j]
        

        
        



