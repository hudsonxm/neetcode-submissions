class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 # buy
        r = 1 # sell
        profit = 0

        while r < len(prices):
            if prices[l] > prices[r]:
                l = r
                r = l + 1
            
            if prices[r] - prices[l] > profit:
                profit = prices[r] - prices[l]
                r += 1
            
            r += 1

        return profit

            

        

            



        