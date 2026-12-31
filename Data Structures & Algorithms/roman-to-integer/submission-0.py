class Solution:
    def romanToInt(self, s: str) -> int:
        """
        Given -  roman numerals
        Convert to integers"""

        convert = {}
        convert["I"] = 1
        convert["V"] = 5
        convert["X"] = 10
        convert["L"] = 50
        convert["C"] = 100
        convert["D"] = 500
        convert["M"] = 1000

        number = 0
        for i, ch in enumerate(s):
            if i + 1 != len(s) and convert.get(ch) < convert.get(s[i + 1]): #If value of roman no is less than next subtract
                number += -convert.get(ch)
            else:
                number += convert.get(ch)
        
        return number