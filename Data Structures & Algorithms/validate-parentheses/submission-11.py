class Solution:
    def isValid(self, s: str) -> bool:
        """
        Given - string s consisiting of bunch of braces and brackets
        Stratrgy - Use a stack"
        """

        pairs = {'(': ')', '[': ']', '{': '}'}
        fofo = []
        for n in s:
            if n in pairs:
                fofo.append(n)
            
            else:
                if len(fofo) == 0:
                    return False
                if pairs[fofo.pop()] != n:
                    return False
        
        if len(fofo) == 0:
            return True
        else:
            return False
