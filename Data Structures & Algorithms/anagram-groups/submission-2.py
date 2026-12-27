from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)  # maps char_count tuple -> list of anagrams

        for s in strs:
            count = [0] * 26  # a through z
            for c in s:
                count[ord(c) - ord('a')] += 1
            
            # Convert list to tuple because lists cannot be dict keys
            res[tuple(count)].append(s)

        return list(res.values())