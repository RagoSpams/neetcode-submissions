class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)             
        res = [1] * n            #Creating res array

        prefix = 1       #Strategy of taking products of all left and right indices seperately then putting em tg       
        for i in range(n):            #This is products of left indices                      
            res[i] = prefix
            prefix *= nums[i]

        postfix = 1
        for i in range(n - 1, -1, -1):                 #This is product of right indices
            res[i] *= postfix #Notice here I multiply to ensure i dont overwrite the work from the left indices. 
            postfix *= nums[i]

        return res