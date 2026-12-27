class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        """
        Given - packages must be shipped within "days" days
         - ith package on conveyor belt has weight of weights[i]
          - Not allowed to load weight more than max weight capacity fo ship

        Task - Return the least weight capacity of the shp that will lead ot packages being delivered on tiem.

        So weights gets split up into days subgroups and each subgroup sum has to be less than equal to shipweightcapacityy

        binary search on min to max ship weight capacity - which is sum(weights)
        """

        minCap = 1000000000    
        if len(weights) == days:
            return max(weights)
        
       
        left = max(weights)
        right = sum(weights)
        while left <= right:
            dayNum = 1
            load = 0
            shipCap = left + (right - left) // 2
            for w in weights:
                if load + w > shipCap:
                    dayNum += 1
                    load = 0
                load += w
            if dayNum <= days:
                minCap = min(minCap, shipCap)
                right = shipCap - 1
            else:
                left = shipCap + 1
        
        return minCap


            




        