class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Given - integer array called prices
        prices[i] is price of coin on ith day
        """

        maxProfit = 0
        bestBuy = 0
        for i, p in enumerate(prices):
            if p > prices[bestBuy]:
                maxProfit = max(maxProfit, p - prices[bestBuy])
            else:
                bestBuy = i
        
        return maxProfit



