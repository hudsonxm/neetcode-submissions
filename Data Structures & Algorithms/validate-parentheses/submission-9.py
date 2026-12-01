class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(',
                ']': '[',
                '}': '{'}
        
        if len(s) < 2:
            return False
        
        for char in s:
            if char in pairs.values():
                stack.append(char)
            else:
                if pairs[char] in stack[-1]:
                    stack.pop(-1)
        
        return not stack
