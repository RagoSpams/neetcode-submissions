class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        Given - Integer array nums
         - Each element nums[i] indicates max jump length at that position.

         Task - Return boolean abt if its possible for it to jump all the way to the end.

        Goal is to get from index 0 to index len(nums) - 1

        How else can I understand if current position is at the goal position?
         """

        furthest = 0
        for i, n in enumerate(nums):
            if i <= furthest:
                furthest = max(furthest, i + n)
            if i > furthest:
                return False
            
        return True
            


        