class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """

        Given - nums and integer k

        Task - return k most frequent elements witing array

        """
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        box = []
        for values in freq:
            box.append((freq[values], values))
        
        box.sort()
        results = []

        for b in range(len(box) - 1, -1, -1):
            if len(results) < k:
                results.append(box[b][1])
            
        return results

