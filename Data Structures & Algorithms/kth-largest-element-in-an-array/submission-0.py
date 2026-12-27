class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        Given - unsorted array of integers - nums
         - integer k

        Task - Return kth largest element in the array.

        #Strategy - sort array and then js find kth value
        """

        nums.sort()
        return nums[len(nums) - k]
