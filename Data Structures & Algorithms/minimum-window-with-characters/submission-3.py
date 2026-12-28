from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # we add strings 
        if t == '': return ''
        countT, window = {}, {}
        
        #having counts for each of the letters in t
        for c in t:
            countT[c] = countT.get(c,0) + 1

        #declare the needed counts of certain numbers and the wants
        have, need = 0, len(countT)

        res, resLen = [-1,-1], float("infinity")

        #left pointer
        l = 0 

    #add curr letter n count
        for r in range(len(s)):
            curr_c = s[r]
            window[curr_c] = window.get(curr_c, 0) + 1
            # if the curr character is in countT, and the numbers match, then we have satisfied one requriement, have thus += 1
            if curr_c in countT and window[curr_c] == countT[curr_c]:
                have += 1
            
            #while we satisfy the requirments for this string.
            while have == need:
                # and if the curr length that contains all substring has a shorter length than before.
                if r - l + 1 < resLen:
                    #then we want to take down l,r to record the total string. Also update the current result length, and shrink the window.
                    res = [l,r]
                    resLen = r - l + 1
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                #go to next character.
                l += 1
        l, r = res
        return s[l:r+1] if resLen != float("infinity") else ''







                

            

