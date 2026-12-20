class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        sorted_s , sorted_t = sorted(s),sorted(t)

        for i in range(len(s)):
            if sorted_s[i] != sorted_t[i]:
                return False
        
        return True

