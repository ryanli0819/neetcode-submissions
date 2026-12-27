from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        while l < len(s2):
            if Counter(s2[l:l+len(s1)]) == Counter(s1):
                return True
            l+=1 
        return False