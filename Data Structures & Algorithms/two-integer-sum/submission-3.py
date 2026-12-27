class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}
        for i, num in enumerate(nums):
            comp = target - num

            if comp in prevMap:
                return[prevMap[comp], i]
            
            prevMap[num] = i