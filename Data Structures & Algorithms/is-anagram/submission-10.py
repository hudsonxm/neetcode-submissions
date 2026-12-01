class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = {} # {char : freq}

        if len(s) != len(t):
            return False

        for char in s:
            if char in freq_s:
                freq_s[char] += 1
            else:
                freq_s[char] = 1

        for char in t:
            if char in freq_s:
                if freq_s[char] - 1 < 0:
                    return False
                else:
                    freq_s[char] -= 1
            else:
                return False

        return True

        




                