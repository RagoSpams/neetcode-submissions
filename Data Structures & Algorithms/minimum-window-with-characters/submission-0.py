class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":             #Edge case 
            return ""

        tCount, winCount = {}, {}
        for c in t:                           #Making hashmap for t string
            tCount[c] = 1 + tCount.get(c, 0)
        need = len(tCount)                   #How many characters we need

        have = 0
        res, resLen = [-1, -1], float("infinity")      #length and indices of window substring
        l = 0

        for r in range(len(s)):
            x = s[r]               
            winCount[x] = 1 + winCount.get(x, 0)              #Updating winCount hashmap

            if x in tCount and winCount[x] == tCount[x]:
                have += 1              #Updating have value

            while have == need:
                # update result if this window is smaller
                if (r - l + 1) < resLen:             #Checking if this is smallest substring
                    res = [l, r]
                    resLen = r - l + 1    #Update indices and len of ccurrent qualifying substring

                # shrink from the left
                winCount[s[l]] -= 1
                if s[l] in tCount and winCount[s[l]] < tCount[s[l]]:
                    have -= 1
                l += 1

        l, r = res
        return s[l : r + 1] if resLen != float("infinity") else ""