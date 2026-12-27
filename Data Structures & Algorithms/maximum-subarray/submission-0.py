class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        Given - array of integers nums

        Task - find subarray with largest sum and return the sum.

        Strategy - Way to get max sum is to maximize large positive values over negative values. Need to keep a running total variable. Whenever running total variable is negative go ahead and start fresh with next variable, also keep a bestsum variable to record ur best sum.

        """

        bestSum = float('-inf')
        runningTotal = 0
        for n in nums:
            runningTotal += n
            bestSum = max(bestSum, runningTotal)
            if runningTotal < 0:
                runningTotal = 0
            
        return bestSum