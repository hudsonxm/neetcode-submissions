class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 # buy
        r = 1 # sell
        maxP = 0

        while r < len(prices):
            if prices[l] > prices[r]:
                l = r
                r = l + 1

            profit = prices[r] - prices[l]

            if profit > maxP:
                maxP = profit

            r += 1

        return maxP

            