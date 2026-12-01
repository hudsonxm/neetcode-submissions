class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums) # [-4, -1, -1, 0, 1, 2]
        res = []

        for i in range(len(nums) - 1):
            l = i + 1
            r = len(nums) - 1

            while l < r:
                curSum = nums[l] + nums[r]

                if curSum < -(nums[i]):
                    l += 1
                elif curSum > -(nums[i]):
                    r -= 1
                else:
                    if sorted([nums[i], nums[l], nums[r]]) not in res:
                        res.append(sorted([nums[i], nums[l], nums[r]]))
                    
                    break
        return res



