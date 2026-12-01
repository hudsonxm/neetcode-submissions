class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 # buy
        r = 1 # sell
        maxP = 0

        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
                r = l + 1
            else:
                profit = prices[r] - prices[l]
                maxP = max(profit, maxP)
            
            r += 1

        return maxP

