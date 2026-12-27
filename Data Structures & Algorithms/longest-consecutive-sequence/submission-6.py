class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        max_seq = 0 #basically instead of going on each value and checking if next one exists - thats inefficient

        for n in nums:  #We are checking when a calue is the start of a sequence and only processing those
            if (n - 1) not in seen: #since if its not a start of a sequence it'll get processed eventually
                length = 1
                while n + length in seen:  #We find if the value before exists, if it doesnt - start of a sequence.
                    length += 1
                max_seq = max(max_seq, length)

        return max_seq