class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        Given - two strings s and t 

        Task - return true if two stings are anagrams of each other.

        """
        seen = {}
        for n in s:
            seen[n] = seen.get(n, 0) + 1
        
        for x in t:
            if x not in seen:
                return False
            seen[x] -= 1
            if seen[x] == 0:
                del seen[x]
        
        if len(seen) == 0:
            return True
        
        else:
            return False
