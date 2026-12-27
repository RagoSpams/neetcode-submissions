class Solution:
    def isValid(self, s: str) -> bool:
        valid = False
        stack = []
        matching = {")" : "(", "}" : "{", "]" : "["}
        for c in s:
            if c == "(" or c == "{" or c == "[":
                stack.append(c)
            elif c == ")" or c == "}" or c == "]":
                if not stack or matching[c] != stack.pop():
                    return False
                else:
                    valid = True
        if stack:
            valid = False
        return valid