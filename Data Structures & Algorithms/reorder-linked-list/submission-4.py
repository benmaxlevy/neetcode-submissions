# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        begRight = slow.next
        # disconnect two LL
        slow.next = None

        # reverse right LL
        prior = None
        curr = begRight

        while curr:
            temp = curr.next
            curr.next = prior
            prior = curr
            curr = temp
        
        # interleave
        left = head
        right = prior

        while left and right:
            tempL = left.next
            tempR = right.next

            left.next = right
            right.next = tempL

            left = tempL
            right = tempR

        return None
