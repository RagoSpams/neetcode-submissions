class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #Method i am using is to add values into a hash map and then find complement for each value as im going through it and checking if complement is in hashmap. If it is not we move to net value in array.

        dataSet = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in dataSet:
                return[dataSet[complement], i]
            dataSet[n] = i
        return False

