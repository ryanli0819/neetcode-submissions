class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Given a arr of int, find the most optimal eating speed so that all piles are eaten in the shortest amount of time.
        # brute force iterating through all the possible eating steps, and see which one is the most efficient across the list, if total hours used more than h, then we want to go to lower numbers, vise versa to search for a better solution
        l, r = 1, max(piles)
        final_k = r #since its the max and is guarenteed to be smaller than other numebrs in list.

        while l <= r:
            
            hour = 0
            k = l + (r-l) // 2 # finding the middle amount of bananas to eat per time.
            
            for p in piles:
                hour += math.ceil(p / k)
            
            if hour <= h:
                r = k - 1
                final_k = min(final_k,k)
            else:
                l = k + 1

        return final_k

