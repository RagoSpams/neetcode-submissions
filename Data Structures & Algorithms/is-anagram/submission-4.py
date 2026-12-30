class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        Given - two strings a and t

        Task - Return true or false based on if theyre anagrarms or not.

        """
        seen = {}
        for n in s:
            seen[n] = seen.get(n, 0) + 1
        
        for x in t:
            if len(seen) == 0:
                return False
            seen[x] = seen.get(x, 0) - 1
            if seen[x] == 0:
                del seen[x]

        if len(seen) == 0:
            return True
        return False