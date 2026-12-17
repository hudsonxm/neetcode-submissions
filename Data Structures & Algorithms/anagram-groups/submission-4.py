class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pairs = {} # {sorted : unsorted}

        for st in strs:
            sorted_s = "".join(sorted(st))

            if sorted_s in pairs:
                pairs[sorted_s].append(st)
            else:
                pairs[sorted_s] = [st]

        return list(pairs.values())