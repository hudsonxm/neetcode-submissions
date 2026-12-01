class Solution:
    def isValid(self, s: str) -> bool:
        seen = []
        pairs = {')': '(',
                 ']': '[',
                 '}': '{'}

        for char in s:
            if char in ['(', '[', '{']:
                seen.append(char)

            elif char in pairs.keys() and pairs[char] == seen[-1]:
                seen.remove(pairs[char])

        return len(seen) < 1

