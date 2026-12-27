class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #so ur given an array of integers called "nums" and then also a target integer
    #return i and j such that it adds up to target


    #Approach - For each value as we go through the array find the complementary value w target and store it in hashmap

        seen = {}
        for i, n in enumerate(nums):
            comp = target - n
            if comp in seen:
                return [seen[comp], i]
            else:
                seen[n] = i


