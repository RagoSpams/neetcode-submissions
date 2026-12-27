class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dataSet = set()
        for n in nums:
            if n in dataSet:
                return True
            dataSet.add(n)
        return False
