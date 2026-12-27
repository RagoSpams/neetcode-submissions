class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        Given - array nums and an integer k

        Task - Find and return k most frequent elements from array

        Strategy - Use hashmap values to have each hashmap w value and frequency and then we just check that. Bucket method where hashmap would show frequencies as keys and values as values.
        """

        seen = {}
        for n in nums:
            seen[n] = seen.get(n, 0) + 1
        
        boxes = [[] for _ in range(len(nums) + 1)]
        for key, val in seen.items():
            boxes[val].append(key)
        
        result = []
        for i in range(len(nums), 0, -1):
            result.extend(boxes[i])
            if len(result) >= k:
                return result