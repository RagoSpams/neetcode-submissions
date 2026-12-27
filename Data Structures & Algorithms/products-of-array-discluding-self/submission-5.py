class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        Given - Integer array "nums"
        
        Task - Return array output every value of output output[i] is the product of all elements except nums[i]

        Strategy - Have a left and right products and then multiply them tg to get output[i] value

        """
        left = [1] * len(nums)
        left[0] =  1
        leftp = 1
        for i in range(1, len(nums)):
            leftp = leftp * nums[i - 1]
            left[i] = leftp
        
        right = [1] * len(nums)
        rightp = 1
        right[len(nums) - 1] = 1
        for i in range(len(nums) - 2, -1, -1):
            rightp = rightp * nums[i + 1]
            right[i] = rightp
        
        out = [0] * len(nums)
        for i in range(0, len(nums)):
            out[i] = left[i] * right[i]
        
        return out

            




