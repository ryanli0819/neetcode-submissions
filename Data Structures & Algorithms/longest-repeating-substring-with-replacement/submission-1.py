from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #we want the major of letters in window.
        # if window size - major <= k, we chilling, other wise we have to shift the left pointer to the right by 1, count the max current count, and del one from left since we are moving the window. res that keeps count of max length of window.
        seen = {}  
        res = 0
        l = 0

        for r in range(len(s)):

            #increase count, also could use counter
            seen[s[r]] = seen.get(s[r],0) + 1

            # while WS - max <= k
            # calculate the max freq
            while (r - l + 1) - max(seen.values()) > k:
                seen[s[l]] -= 1
                l += 1
            
            res = max(res,r - l + 1)
        return res



