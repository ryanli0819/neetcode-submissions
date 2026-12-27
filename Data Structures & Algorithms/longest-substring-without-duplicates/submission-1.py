class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        seenC = set()
        res = 0

        for r in range(len(s)):
            while s[r] in seenC:
                seenC.remove(s[l])
                l += 1
            seenC.add(s[r])
            res = max(res,r-l+1)
        return res