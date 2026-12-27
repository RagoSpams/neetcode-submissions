class Solution:
    def isPalindrome(self, s: str) -> bool:
        valid = False
        cleaned_array = []

        for char in s:
            if char.isalnum():
                cleaned_array.append(char.lower())
        cleaned = "".join(cleaned_array)

        for i in range(int(len(cleaned) / 2)):
                if cleaned[i] !=cleaned[len(cleaned) - 1 - i]:
                    return valid
        valid = True    
        return valid