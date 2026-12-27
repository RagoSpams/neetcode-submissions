class Solution:
    def search(self, nums: List[int], target: int) -> int:
        res = nums[0]
        if res == target:
            return 0
        l = 0
        r = len(nums) - 1
        m = int((l + r) / 2)
        while l <= r:
            if nums[m] == target:
                return m
            if nums[l] <= nums[m]:        #Check if left part is sorted 
                if nums[l] <= target < nums[m]: #Check if target within range of l and m
                    r = m - 1
                    m = int((l + r) / 2)
                else:
                    l = m + 1
                    m = int((l + r) / 2)
            else:          #right part is sorted
                if nums[m] <= target <= nums[r]:
                    l = m + 1
                    m = int((l + r) / 2)
                else:
                    r = m - 1
                    m = int((l + r) / 2)
        return -1

        

            
