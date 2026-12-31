class Solution:
    def isValid(self, s: str) -> bool:
        
        pairs = {'(':')', '{':'}', '[':']'}
        stack = []

        for n in s:
            if n == "(" or n == "{" or n == "[":
                stack.append(n)
            if n == ")" or n == '}' or n == ']':
                if len(stack) != 0:
                    if n != pairs[stack.pop()]:
                        return False
                else:
                    return False
        
        if len(stack) == 0:
            return True
        return False