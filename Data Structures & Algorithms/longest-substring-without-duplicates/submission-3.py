class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        Given - string s

        Task - Find length of longest substring without duplicate characters.

        Strategy - Keep a running count of susbtring length, keep a bestLength variable taht tracks longest substring seen so far. If we see duplicate then start from uplicate and continue. Use hashmap to understand if seen duplicate.
    
    abcabca - abc, bca, cab, 

    """

        start = 0
        maxSeen = 0
        seen = {}
        for i, n in enumerate(s):
            if n in seen:
                start = max(start, seen[n] + 1)    
            
            seen[n] = i
            maxSeen = max(maxSeen, i - start + 1)

        return maxSeen
                




            
