class Solution:
    #encode: from string to list
    #decode is the way back
    def encode(self, strs: List[str]) -> str:
        #identify length of word by locating it with #
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res
    def decode(self, s: str) -> List[str]:
        res, i = [], 0
        
        while i < len(s):
            j = i
            while str(s[j]) != "#":
                j+=1
            length = int(s[i:j])
            res.append(s[j+1 : j+1 + length])
            i = j+1 + length

        return res

