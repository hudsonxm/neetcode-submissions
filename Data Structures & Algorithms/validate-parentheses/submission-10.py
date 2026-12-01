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
                if pairs[char] not in stack:
                    return False
                
                
                if pairs[char] in stack[-1]:
                    stack.pop(-1)
        
        return not stack
