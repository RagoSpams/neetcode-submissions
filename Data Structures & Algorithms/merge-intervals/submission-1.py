class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        Given - array of intervals where int


        Stratrgy - We know that current end <= next start value for two intervals to be overlapping.
        """
        intervals.sort()
        result = [intervals[0]]
        
        for n in intervals[1:]:
            if result[-1][1] >= n[0]:
                result[-1][1] = max(result[-1][1], n[1])
            
            else:
                result.append(n)


        return result



