class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices) - 1):
            if prices[i] >= prices[i + 1]:
                continue
            count = 1
            while count + i + 1 <= len(prices) and prices[i] < prices[i + count]:
                diff = prices[i + count] - prices[i]
                profit = max(diff, profit)
                count += 1
        return profit

