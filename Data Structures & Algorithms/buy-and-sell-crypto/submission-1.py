class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        best = 0
        
        while r < len(prices):
            if prices[l] < prices[r]:
                if prices[r] - prices[l] > best:
                    best = prices[r] - prices[l]
                r += 1
            else:
                l += 1
                r = l + 1

        return best
