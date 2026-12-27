# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev, curr = None, head

        while curr:     #while current is a valid value
            next_value = curr.next
            curr.next = prev
            prev = curr
            curr = next_value
        return prev      #return prev since curr would be None by the time the while loop completes