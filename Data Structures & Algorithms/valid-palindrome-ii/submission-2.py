class Solution:
    def validPalindrome(self, s: str) -> bool:
        """
        Given - string s
        Task - return true if s can be a palindrome after deleting at most one character from it

        """

        left = 0
        right = len(s) - 1

        #To js check whether a string is a palindrome

        while left <= right:
            if s[left] != s[right]: #U see a mismatch either letter l or r could be the problem, remove both and check if palindro 
                skipLeft = s[left + 1: right + 1]
                skipRight = s[left: right]
                return skipLeft == skipLeft[::-1] or skipRight == skipRight[::-1]
            left += 1
            right -= 1
        
        return True
