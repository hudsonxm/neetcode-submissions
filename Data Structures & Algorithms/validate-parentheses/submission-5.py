class Solution:
    def isValid(self, s: str) -> bool:
        seen = []
        pairs = {')': '(',
                 ']': '[',
                 '}': '{'}

        if len(s) < 2:
            return False
        
        for char in s:
            if char in ['(', '[', '{']:
                seen.append(char)

            elif seen and pairs[char] == seen[-1]:
                seen.pop(-1)

        return len(seen) < 1

