class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pairs = {} # {sorted : unsorted}

        for s in strs:
            sorted_s = "".join(sorted(s))

            if sorted_s in pairs:
                pairs[sorted_s].append(s)
            else:
                pairs[sorted_s] = [s]

        return list(pairs.values())