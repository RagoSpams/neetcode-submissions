class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        """ 
        Given - string s consisting of lowercase english letters

        Task - split the string into as many substrings as possible while ensuring each letter apearts in at most one substring 

         - basically a letter is limited to a substring

        substring would def include first and last occuranc eof a character so find those
         """
        results = []
        seen = {}
        for i, n in enumerate(s):
            seen[n] = i
        
        start = 0
        end = 0

        for i, ch in enumerate(s):
            end = max(end, seen[ch])      #Essentially yk that the letter is never gna be seen again in another substring
            if i == end:               #therefore yk the end is gna be the end ch index of
                results.append(end - start + 1)
                start = i + 1
        
        return results
        

        
        






