class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        seen = set()

        for num in nums:    
            if num in seen:
                seen.discard(num)
            else:
                seen.add(num)

        if len(seen) >= 1:
            return list(seen)[0]