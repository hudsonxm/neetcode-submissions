class Solution:
    def isValid(self, s: str) -> bool:
        seen = []
        pairs = {')': '(',
                 ']': '[',
                 '}': '{'}

        for char in s:
            if char in ['(', '[', '{']:
                seen.append(char)

            elif seen and pairs[char] == seen[-1]:
                seen.pop(-1)

            else:
                return False

        return len(seen) < 1

