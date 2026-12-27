class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        isThere = set(nums)
        greatestLength = 0

        for n in nums:
            if n - 1 not in isThere:
                length = 0
                while n + length in isThere:
                    length += 1
                greatestLength = max(greatestLength, length)

        return greatestLength

