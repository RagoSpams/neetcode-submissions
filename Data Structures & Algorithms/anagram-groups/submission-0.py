class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord("a")] += 1

            result[tuple(count)].append(s)      #tuple just makes it unchangeable. Python checks result for this count array. If not there creates new list with this tuple count. If there it adds this string into that list with same character frequencies

        return list(result.values())