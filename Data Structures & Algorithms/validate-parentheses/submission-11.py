class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(',
                ']': '[',
                '}': '{'}
        
        for char in s:
            if char in pairs.values():
                stack.append(char)
            else:
                if stack and pairs[char] in stack[-1]:
                    stack.pop(-1)
        
        return not stack
