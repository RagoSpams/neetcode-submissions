class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Given - Integer array "prices" prices[i] is price of coin on ith day

        Task - Choose a single day to buy one coin and a different day in duture to sell it for MAX PROFIT

        Strategy - We can have a running variable for greates profit so far that we return at the end of processing the array, 

        """

        maxprofit = 0
        lowest = prices[0]
        for n in prices:
            if n < lowest:
                lowest = n
            
            profit = n - lowest

            if profit > maxprofit:
                maxprofit = profit
        
        return maxprofit
            
