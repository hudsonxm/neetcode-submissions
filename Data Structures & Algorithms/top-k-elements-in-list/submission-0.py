class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_frequency = {}
        output = []

        for num in nums:
            if num in num_to_frequency:
                num_to_frequency[num] += 1
            else:
                num_to_frequency[num] = 1
        
        sorted_nums = sorted(
            num_to_frequency,
            key=lambda num: num_to_frequency[num],
            reverse=True
        )

        return sorted_nums[:k]


