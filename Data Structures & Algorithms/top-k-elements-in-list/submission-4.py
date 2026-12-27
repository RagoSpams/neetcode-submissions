class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqCount = {}                      #Make a hash map that essentially stores frequencies of numbers
        for n in nums:
            freqCount[n] = freqCount.get(n, 0) + 1

        
        freqBucket = []         #Use bucket sort algorithm - where make a list of the length of the og array
        for _ in range (len(nums) + 1): #Since freq of any one element cant be more than len(nums)
            freqBucket.append([])  #At each index of this list you create a sub list where you store numbers that come  that frequently

        for num, count in freqCount.items():   #fILLING UP THE BUCKET SORT ARRAY
            freqBucket[count].append(num)

        res = []   #Looping thru bucket sort array to find highest freq Values
        for i in range (len(freqBucket) - 1, 0, -1):
            for num in freqBucket[i]:   #important line especially if there are values that have same frequency.
                res.append(num)
                if len(res) == k:
                    return res