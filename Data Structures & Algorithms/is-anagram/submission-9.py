class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_s = {} # {char : freq}

        if len(s) != len(t):
            return False

        for char in s:
            if char in seen_s:
                seen_s[char] += 1
            else:
                seen_s[char] = 1

        for char in t:
            if char in seen_s:
                if seen_s[char] - 1 < 0:
                    return False
                else:
                    seen_s[char] -= 1
            else:
                return False
                
        return True

        




                