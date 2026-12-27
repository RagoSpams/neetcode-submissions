class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #Given - array of strings called "strs"
        
        #Task - Group all of the anagrams 

        #Strategy - for each word i sort itinto alphabetical order then match it to a group and add original word to that group.

        groups = {}
        for s in strs:
            ordered = "".join(sorted(s))
            if ordered not in groups:
                groups[ordered] = []
            groups[ordered].append(s)

        return list(groups.values())           
