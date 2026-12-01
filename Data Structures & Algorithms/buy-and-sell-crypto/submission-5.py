class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 # buy
        r = 1 # sell

        while r < len(prices):
            while prices[r] < prices[l]:
                l = r
                r = l + 1

            best = 0
            while prices[r] > best:
                best = prices[r]
                r += 1
            
            profit = prices[r] - prices[l]

        return profit
            

        

            



        