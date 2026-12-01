class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # { num : index }

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return sorted([i, seen[complement]])

            seen[num] = i