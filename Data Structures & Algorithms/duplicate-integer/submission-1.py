class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_count = {}

        for num in nums:
            seen_count[num] = 1 + seen_count.get(num, 0)
        
        for i in seen_count.values():
            if i != 1:
                return True
        return False