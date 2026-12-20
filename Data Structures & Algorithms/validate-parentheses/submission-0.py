class Solution:
    def isValid(self, s: str) -> bool:
        key = {'(':')', '{':'}', '[':']'}
        stack = []
        for ch in s:
            if ch in key:
                stack.append(ch)
            elif stack and key[stack[-1]] == ch:
                stack.pop()
            else:
                return False
        return len(stack) == 0