class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqCount = {}
        for n in nums:
            freqCount[n] = freqCount.get(n, 0) + 1

        
        freqBucket = []
        for _ in range (len(nums) + 1):
            freqBucket.append([])

        for num, count in freqCount.items():
            freqBucket[count].append(num)

        res = []
        for i in range (len(freqBucket) - 1, 0, -1):
            for num in freqBucket[i]:
                res.append(num)
                if len(res) == k:
                    return res