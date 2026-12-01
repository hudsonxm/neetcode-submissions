class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        idx = {} # {num : index}

        for i in range(len(numbers)-1):
            compl = target - numbers[i]

            if compl in numbers[i+1:] and i + 1 < numbers.index(compl) + 1:
                return sorted([i+1, numbers.index(compl) + 1])

            idx[numbers[i]] = i
        return []