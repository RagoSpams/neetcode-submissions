class Solution:
    def isValid(self, s: str) -> bool:
        valid = False
        stack = []
        matching = {")" : "(", "}" : "{", "]" : "["} #haskmap to correlate pairs
        for c in s:
            if c == "(" or c == "{" or c == "[":   #Add open ones to stack 
                stack.append(c)
            elif c == ")" or c == "}" or c == "]":  #Check closed against open
                if not stack or matching[c] != stack.pop():
                    return False    #If doesnt match immediately return False
                else:
                    valid = True
        if len(stack) > 0: #if theres something sitting in stack
            valid = False
        return valid