class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Given - string s consisting of only uppercase english characters
         - integer k 

        -  can choose up to k characters of the string and the replace with any other uppercase english character

        Task - after k replacements, return length of longest substring which contains only 1 ch.

        Using sliding window technique w left and right pointers we can keep expanding sliding window when its same letter if its different letter what we can do is 
        """

        maxFreq = 0
        left = 0
        best = 0
        count = {}
        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1
            maxFreq = max(maxFreq, count[s[right]])

            while (right - left + 1) - maxFreq > k:
                count[s[left]] = count.get(s[left]) - 1
                left += 1
            
            best = max(best, right - left + 1)

        return best

        