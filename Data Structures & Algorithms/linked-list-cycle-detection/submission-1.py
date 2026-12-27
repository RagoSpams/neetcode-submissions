# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        valid = False

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                valid = True
                return valid
        return valid