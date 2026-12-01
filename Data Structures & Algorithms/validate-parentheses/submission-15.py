class Solution:
    def isValid(self, s: str) -> bool:
        opens = []
        pairs = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }

        for char in s:
            if char in pairs:
                if opens and pairs[char] == opens[-1]:
                    opens.pop()
                else:
                    return False
            else:
                opens.append(char)

        return not opens

            
