class Solution:
    import math
    def search(self, nums: List[int], target: int) -> int:
        """
        Given - Array of length n - sorted in ascending order
         - Then it has been rotated between 1 and n times.
           Rotation defined as moving the last element to the front.

           If array rotated n times - original array

        Task - return index of target within nums. or -1 if not present.

        [1 2 3 4 5 6] after 4 rotations [3 4 5 6 1 2]

        """

        left = 0
        right = len(nums) - 1

        while left < right:
            middle = left + (right - left)//2

            if nums[right] < nums[middle]:  #we know we gotta search right now 
                left = middle + 1
            
            else:
                right = middle
        #now we have left and right values at values at pivots
        
        if target <= nums[-1] and target >= nums[left]:
            lo = left
            hi = len(nums) - 1
            while lo <= hi:
                mid = lo + (hi - lo)//2
                
                if target == nums[mid]:
                    return mid
                elif target < nums[mid]:
                    hi = mid - 1
                elif target > nums[mid]:
                    lo = mid + 1 
        elif target >= nums[0] and target <= nums[left - 1]:
            lo = 0
            hi = left - 1
            while lo <= hi:
                mid = lo + (hi - lo)//2
                
                if target == nums[mid]:
                    return mid
                elif target < nums[mid]:
                    hi = mid - 1
                elif target > nums[mid]:
                    lo = mid + 1 
        return -1


            




