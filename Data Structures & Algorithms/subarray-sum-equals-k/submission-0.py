class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        '''Given - Array of integers - "nums"
                  - integer - k

            Task - Return total number of subarrays whose sum equal k

            STrategy - Right total - left total for any running sum value  
            '''

        count = 0
        R = 0
        grouped = {}
        grouped[0] = 1

        for n in nums:
            R += n
            count += grouped.get(R - k, 0)
            grouped[R] = grouped.get(R, 0) + 1

        return count

