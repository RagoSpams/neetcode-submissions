class Solution:
    import math
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        Given - array piles where piles[i] is the number of bananas in the ith pile 
         - integer h which represents number of hours to eat all the bananas

         We decide the banans per hour eating rate of k.
         

         Task - Choose banans eater per hour rate - k
          - Choose a pile of bananas and eat k bananas from that pile (basically eat for an hr)
           - If pile has less than k bananas you can finish eating pile, can only eat from one pile per hour

           So basically piles[i] / k and if remainder + 1 for all i needs to be less than h value right.

        """

      
        
        
        
        #Testing part
        bestSpeed = max(piles)
        left = 1
        right = max(piles)
        while left <= right:
            k = left + (right - left) // 2
            total = 0
            for n in piles:
                total += math.ceil(n / k)
            if total <= h:
                bestSpeed  = min(k, bestSpeed)
                right = k - 1
            else:
                left = k + 1

        return bestSpeed
                

      





