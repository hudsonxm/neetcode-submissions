class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq = {}
        extra = []

        for num in nums:
            if num in freq:
                extra.append(num)
            else:
                freq[num] = 1

        return len(extra) >= 1