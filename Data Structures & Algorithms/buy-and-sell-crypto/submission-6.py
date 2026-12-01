class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 # buy
        r = 1 # sell

        while r < len(prices):
            while prices[l] > prices[r]:
                l = r
                r = l + 1
            
            profit = 0
            if prices[r] - prices[l] > profit:
                profit = prices[r] - prices[l]
                r += 1
            
            r += 1

        return profit

            

        

            



        