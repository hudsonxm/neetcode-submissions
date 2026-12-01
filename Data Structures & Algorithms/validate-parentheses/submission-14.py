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
                if pairs[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
        
        return not stack
