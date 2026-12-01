class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            compl = target - nums[i] # target = 7, nums[i] = 3, compl = 4

            if compl in seen:
                return sorted([i, seen[compl]])
            
            seen[nums[i]] = i

                