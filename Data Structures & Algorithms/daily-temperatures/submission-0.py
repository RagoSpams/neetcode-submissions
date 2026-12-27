class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        Given - array of integers temperatures
         - temperatures[i] represents daily temperature on ith day.

        Task - return an array result where result[i] is number of days after the ith day before a warmer temoerature appeats on a future day.

        Strategy - Thinking of using a stack and a 

        """
        seen = []
        results = [0] * len(temperatures)
        for i, n in enumerate(temperatures):
            while len(seen) != 0 and n > temperatures[seen[-1]]:
                val = seen.pop()
                results[val] = i - val

            seen.append(i)
            
        return results
            
