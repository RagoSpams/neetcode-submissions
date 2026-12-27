class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        """
        Given - array of positive integers nums
         - positive integer target

        Task - return minimal length of a subarray whose sum is greater than or equal to target

        Use sliding window

        """

        minSeen = 1000000
        left = 0
        right = 0
        sum = 0
        
        for right in range(0, len(nums)):
            sum += nums[right]
            while sum >= target:
                minSeen = min(minSeen, right - left + 1)
                sum -= nums[left]
                left += 1
            
            
        if minSeen == 1000000:
            return 0
        return minSeen
            