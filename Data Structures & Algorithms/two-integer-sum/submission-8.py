class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Given - array of integers nums
         - integer target

         Rerurn indices i and j such that hose values add up to target.

         """
        seen = {}

        for i, n in enumerate(nums):
            if target - n in seen:
                return [seen[target - n], i]
            seen[n] = i
            

