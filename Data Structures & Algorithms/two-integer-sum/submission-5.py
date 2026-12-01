class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for i in range(len(nums)):
            compl = target - nums[i] # target = 7, nums[i] = 3, compl = 4

            if compl in nums and i != len(nums) - 1:
                return sorted([i, nums[i+1:].index(compl)])

                