class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """2
        Given - array of distinct integers - nums - in ascending order
        integer - target

        Strategy - Use middle to split values if target is lesser than middle value look left, else look right

        """

        left = 0
        right = len(nums) - 1
        
        while left <= right:
            mid = left + (right - left) // 2
        
            if target == nums[mid]:
                return mid
        
            elif target < nums[mid]:
                right = mid - 1
        
            elif target > nums[mid]:
                left = mid + 1

        return -1

