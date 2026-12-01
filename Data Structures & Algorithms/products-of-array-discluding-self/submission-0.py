import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zeros = 0
        res = []

        for num in nums:
            if num != 0:
                prod *= num
            else:
                zeros += 1

        for num in nums:
            if zeros >= 2:
                res.append(0)
            elif zeros == 1:
                if num == 0:
                    res.append(prod)
                else:
                    res.append(0)
            else:
                res.append(prod // num)

        return res


        



