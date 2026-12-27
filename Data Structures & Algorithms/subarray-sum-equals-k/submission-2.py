class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        #Given - array of integers nums
             # - And an integer - k

        """
        Task - return totoal number of subarrays whose sum equals k

        Strategy - Keep a running sum of all values for each value check if R - k seen before as a running total, how many ever times its been seen you add it to count since thats that many starting points for more subarrays.

        """
        count = 0
        R = 0
        seen = {}
        seen[0] = 1

        for n in nums:
            R += n
            count += seen.get(R - k, 0)
            seen[R] = seen.get(R, 0) + 1


        return count
